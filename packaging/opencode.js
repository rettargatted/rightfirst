// taskoutfit for OpenCode, versions 1 and 2. The rules and the choice of a profession card are made by scripts/elsewhere.py.
// Any failure leaves the message as it was.
import { execFile } from "node:child_process"
import { readFileSync, readdirSync } from "node:fs"
import { dirname, join } from "node:path"
import { fileURLToPath } from "node:url"

const root = dirname(fileURLToPath(import.meta.url))
const skills = join(root, "skills")
const shell = /^(bash|shell)$/
const watched = /^(bash|shell|edit|write|patch|apply_patch|multiedit)$/

const ask = (event, input) =>
  new Promise((done) => {
    const child = execFile("python3", [join(root, "scripts/elsewhere.py"), "opencode", event], { timeout: 10000, maxBuffer: 4e6 }, (error, out) => {
      try {
        done(error || !out.trim() ? {} : JSON.parse(out))
      } catch {
        done({})
      }
    })
    child.on("error", () => done({}))
    child.stdin.on("error", () => {})
    child.stdin.end(JSON.stringify(input))
  })

// "---\nname: x\ndescription: y\n---\nbody"
const parse = (path) => {
  const [, head, body] = readFileSync(path, "utf8").match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/)
  const field = (name) => head.match(new RegExp(`^${name}: (.*)$`, "m"))?.[1] ?? ""
  return { name: field("name"), description: field("description"), body: body.trim() }
}
const agents = () => readdirSync(join(root, "agents/opencode")).filter((f) => f.endsWith(".md")).map((f) => parse(join(root, "agents/opencode", f)))

// A less expensive model of the same provider, or undefined: then the model of the person stays.
// steps: [the model of the person, the replacement, also for ordinary work]
const steps = [
  [/opus|fable/, /sonnet/, true],
  [/sonnet/, /haiku/, false],
  [/(^|[-/])pro\b/, /flash(?!-?lite)/, false],
  [/gpt-(?!.*(mini|nano))/, /gpt-.*mini/, false],
]
const cheaper = (list, current, need, economical) => {
  const now = list.find((m) => m.id === current)
  if (!now || !["simple", "ordinary"].includes(need)) return
  const step = steps.find(([from, , ordinary]) => from.test(now.id) && (need === "simple" || ordinary || economical))
  if (!step || (now.id.includes("sonnet") && need !== "simple")) return
  return list
    .filter((m) => step[1].test(m.id) && m.usable && m.price < now.price && m.context >= (need === "simple" ? Math.min(now.context, 100000) : now.context))
    .sort((a, b) => b.released - a.released || a.price - b.price)[0]?.id
}
const price = (c) => (c?.input ?? 0) + (c?.output ?? 0)
const ofV1 = (m) => ({ id: m.id, usable: m.tool_call !== false && m.capabilities?.toolcall !== false && !["alpha", "deprecated"].includes(m.status), price: price(m.cost), context: m.limit?.context ?? 0, released: Date.parse(m.release_date) || 0 })
const ofV2 = (m) => ({ provider: m.providerID, id: m.id, usable: m.enabled && m.status === "active" && m.capabilities?.tools !== false, price: price(m.cost?.[0]), context: m.limit?.context ?? 0, released: Number(m.time?.released) || 0 })

// Version 1
const server = async ({ client, directory } = {}) => {
  const cwd = directory ?? process.cwd()
  let providers
  const listOf = async (id) => {
    providers ??= client.config.providers().then((r) => r.data?.providers ?? [])
    const found = (await providers).find((p) => p.id === id)
    return Object.values(found?.models ?? {}).map(ofV1)
  }
  const rules = new Map()
  const rulesOf = (id) => rules.get(id) ?? rules.set(id, ask("start", { sessionID: id, cwd }).then((r) => r.text)).get(id)
  return {
    config: async (config) => {
      config.skills = { ...config.skills, paths: [...(config.skills?.paths ?? []), skills] }
      config.agent ??= {}
      for (const a of agents()) config.agent[a.name] ??= { description: a.description, mode: "subagent", prompt: a.body, permission: { edit: "deny" } }
    },
    "chat.message": async (input, output) => {
      const said = output.parts.filter((p) => p.type === "text" && !p.synthetic)
      if (!said.length) return
      const { text, need, economical } = await ask("prompt", { sessionID: input.sessionID, cwd, prompt: said.map((p) => p.text).join("\n") })
      try {
        const now = output.message?.model
        const id = need && now && cheaper(await listOf(now.providerID), now.modelID, need, economical)
        if (id) output.message.model = { providerID: now.providerID, modelID: id }
      } catch {} // the model of the person stays
      const last = said[said.length - 1]
      if (text) output.parts.push({ id: `${last.id}t`, sessionID: last.sessionID, messageID: last.messageID, type: "text", text, synthetic: true })
    },
    "experimental.chat.system.transform": async (input, output) => {
      const text = input.sessionID && (await rulesOf(input.sessionID))
      if (text) output.system.push(text)
    },
    "tool.execute.before": async (input, output) => {
      const { decision, reason } = watched.test(input.tool) ? await ask("before", { sessionID: input.sessionID, cwd, tool: input.tool, args: output.args }) : {}
      if (decision === "deny") throw new Error(reason)
    },
    "tool.execute.after": async (input, output) => {
      if (!shell.test(input.tool) || !(output.output?.length >= 3000)) return
      const { text } = await ask("after", { sessionID: input.sessionID, cwd, tool: input.tool, args: input.args, output: output.output })
      if (text) output.output = text
    },
  }
}

// Version 2
const setup = async (ctx) => {
  const cwd = process.cwd()
  const needs = new Map()
  let models = []
  const rules = new Map()
  const cards = new Map()
  const rulesOf = (id) => rules.get(id) ?? rules.set(id, ask("start", { sessionID: id, cwd }).then((r) => r.text)).get(id)
  await ctx.skill.transform((editor) => {
    for (const dir of readdirSync(skills)) {
      const path = join(skills, dir, "SKILL.md")
      const s = parse(path)
      if (!editor.get(s.name)) editor.add({ id: s.name, name: s.name, description: s.description, path, content: s.body })
    }
  })
  await ctx.agent.transform((editor) => {
    for (const a of agents())
      editor.update(a.name, (agent) => {
        agent.description = a.description
        agent.mode = "subagent"
        agent.system = a.body
        agent.permissions.push({ action: "edit", resource: "*", effect: "deny" })
      })
  })
  await ctx.session.hook("prompt", async (event) => {
    const { text, need, economical } = await ask("prompt", { sessionID: event.sessionID, cwd, prompt: event.prompt.text })
    needs.set(event.sessionID, { need, economical })
    if (text) cards.set(event.sessionID, text) // stays until the next card, so that the cached beginning of the request changes rarely
  })
  try {
    await ctx.model.transform((editor) => {
      models = editor.list().map(ofV2)
    })
    await ctx.session.hook("experimental.model.resolve", async (event) => {
      const { need, economical } = needs.get(event.sessionID) ?? {}
      const id = event.kind === "primary" && need && cheaper(models.filter((m) => m.provider === event.model.providerID), event.model.id, need, economical)
      if (id) event.model = { providerID: event.model.providerID, id }
    })
  } catch {} // this version has no choice of the model for plugins
  await ctx.tool.hook("execute.before", async (event) => {
    const { decision, reason } = watched.test(event.tool) ? await ask("before", { sessionID: event.sessionID, cwd, tool: event.tool, args: event.input }) : {}
    if (decision === "deny") throw Object.assign(new Error(reason), { _tag: "Tool.Error" })
  })
  await ctx.tool.hook("execute.after", async (event) => {
    const body = event.result?.content ?? event.result?.output
    const part = Array.isArray(body) ? body.find((p) => p.type === "text") : undefined
    const long = part?.text ?? body
    if (event.status !== "completed" || !shell.test(event.tool) || typeof long !== "string" || long.length < 3000) return
    const { text } = await ask("after", { sessionID: event.sessionID, cwd, tool: event.tool, args: event.input, output: long })
    if (!text) return
    if (part) part.text = text
    else event.result[event.result.content === undefined ? "output" : "content"] = text
  })
  await ctx.session.hook("context", async (event) => {
    for (const text of [await rulesOf(event.sessionID), cards.get(event.sessionID)]) if (text) event.system.push({ type: "text", text })
  })
}

export default { id: "taskoutfit", setup, server }
