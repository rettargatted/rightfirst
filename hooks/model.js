// Sends a request to a less expensive model where scripts/taskoutfit.py decided that this is enough.
// It only steps down from the person's own choice, never up. No decision on file, or any failure: the person's model answers.
const families = ['haiku', 'sonnet', 'opus', 'fable']  // from the least to the most capable
const names = { haiku: 'Haiku', sonnet: 'Sonnet', opus: 'Opus', fable: 'Fable' }
const family = model => families.findIndex(f => model.includes(f))
const steps = {  // the person's model: who answers which request; what is not named here stays with that model
  fable: { simple: 'sonnet', ordinary: 'sonnet', important: 'opus' },
  opus: { simple: 'sonnet', ordinary: 'sonnet' },
  sonnet: { simple: 'haiku' },
}
let last = -1      // the model of the chat as Claude Code names it, as a place in families
let own = false    // the person chose a more capable model during this chat, or the other one did not answer: leave the chat alone
let named = true

const folder = async $ => `${(await $.env.get('CLAUDE_CONFIG_DIR')) || (await $.env.get('HOME')) + '/.claude'}/taskoutfit/model`

export const register = on => {
  on('turn.step', async function* ($, e, next) {
    if (e.agentId !== undefined) return yield* next(e)  // the agents have models of their own
    const chat = family(e.model), changed = chat !== last
    if (last >= 0 && chat > last) own = true
    last = chat
    let dir = '', file = '', pick = ''
    try {
      dir = await folder($)
      file = `${dir}/${await $.session.id()}`
      if (changed) await $.fs.write(`${file}.on`, families[chat] ?? '')  // for the script: which model the chat runs on
      pick = (await $.fs.read(file)).trim()
      if (own && pick !== 'own') await $.fs.write(file, pick = 'own')  // the script and a resumed chat respect it too
    } catch {}  // no decision for this chat
    const model = own ? undefined : steps[families[chat]]?.[pick]
    if (!model) {
      $.ui.status(undefined)
      return yield* next(e)
    }
    $.ui.status(`${names[model]} for this request`)
    const result = yield* next({ ...e, model })
    if (result.stopReason === null && !result.usage && !next.signal.aborted) {
      own = true
      await $.fs.write(file, 'own').catch(() => {})
      $.ui.status(undefined)
      return yield* next(e)
    }
    named = await $.fs.read(`${dir}/named`).then(() => true, () => false)
    return result
  })

  on('turn.complete', async ($, e, next) => {
    const done = await next(e)
    if (named || e.agentId !== undefined || e.reason !== 'answer') return done
    named = true
    await $.fs.write(`${await folder($)}/named`, '')
    return { text: 'taskoutfit: requests that do not need the model of this chat are answered by a less expensive one, important requests by a more capable one. To switch this off: taskoutfit off model. This note appears once.' }
  })
}
