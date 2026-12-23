// taskoutfit for OpenCode, versions 1 and 2. The rules and the choice of a profession card are made by scripts/elsewhere.py.
// Any failure leaves the message as it was.
import { execFile } from "node:child_process"
import { readFileSync, readdirSync } from "node:fs"
import { dirname, join } from "node:path"
import { fileURLToPath } from "node:url"

const root = dirname(fileURLToPath(import.meta.url))
const skills = join(root, "skills")

const ask = (event, input) =>
  new Promise((done) => {
    const child = execFile("python3", [join(root, "scripts/elsewhere.py"), "opencode", event], { timeout: 10000, maxBuffer: 4e6 }, (error, out) => {
      try {
        done(error || !out.trim() ? "" : JSON.parse(out).text || "")
      } catch {
        done("")
      }
    })
    child.on("error", () => done(""))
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

// Version 1
const server = async () => {
  const rules = new Map()
  const rulesOf = (id) => rules.get(id) ?? rules.set(id, ask("start", { sessionID: id })).get(id)
  return {
    config: async (config) => {
      config.skills = { ...config.skills, paths: [...(config.skills?.paths ?? []), skills] }
      config.agent ??= {}
      for (const a of agents()) config.agent[a.name] ??= { description: a.description, mode: "subagent", prompt: a.body, permission: { edit: "deny" } }
    },
    "chat.message": async (input, output) => {
      const said = output.parts.filter((p) => p.type === "text" && !p.synthetic)
      if (!said.length) return
      const text = await ask("prompt", { sessionID: input.sessionID, prompt: said.map((p) => p.text).join("\n") })
      const last = said[said.length - 1]
      if (text) output.parts.push({ id: `${last.id}t`, sessionID: last.sessionID, messageID: last.messageID, type: "text", text, synthetic: true })
    },
    "experimental.chat.system.transform": async (input, output) => {
      const text = input.sessionID && (await rulesOf(input.sessionID))
      if (text) output.system.push(text)
    },
  }
}

// Version 2
const setup = async (ctx) => {
  const rules = new Map()
  const cards = new Map()
  const rulesOf = (id) => rules.get(id) ?? rules.set(id, ask("start", { sessionID: id })).get(id)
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
    const text = await ask("prompt", { sessionID: event.sessionID, prompt: event.prompt.text })
    if (text) cards.set(event.sessionID, text) // stays until the next card, so that the cached beginning of the request changes rarely
  })
  await ctx.session.hook("context", async (event) => {
    for (const text of [await rulesOf(event.sessionID), cards.get(event.sessionID)]) if (text) event.system.push({ type: "text", text })
  })
}

export default { id: "taskoutfit", setup, server }
