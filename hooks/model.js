// Sends the requests of a chat that runs on Opus to Sonnet where scripts/taskoutfit.py decided that this is enough.
// It only steps down from the person's own choice, never up. No decision on file, or any failure: the person's model answers.
let last = ''      // the model of the chat as Claude Code names it
let own = false    // the person chose Opus during this chat, or Sonnet did not answer: leave the chat alone
let named = true

export const register = on => {
  on('turn.step', async function* ($, e, next) {
    if (e.agentId !== undefined) return yield* next(e)  // the agents have models of their own
    const opus = e.model.includes('opus')
    if (opus && last && !last.includes('opus')) own = true
    last = e.model
    let dir = '', file = '', pick = ''
    if (opus) {
      try {
        dir = `${(await $.env.get('CLAUDE_CONFIG_DIR')) || (await $.env.get('HOME')) + '/.claude'}/taskoutfit/model`
        file = `${dir}/${await $.session.id()}`
        pick = (await $.fs.read(file)).trim()
        if (own && pick !== 'own') await $.fs.write(file, pick = 'own')  // the script and a resumed chat respect it too
      } catch {}  // no decision for this chat
    }
    if (own || pick !== 'sonnet') {
      $.ui.status(undefined)
      return yield* next(e)
    }
    $.ui.status('Sonnet for this request')
    const result = yield* next({ ...e, model: 'sonnet' })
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
    const dir = `${(await $.env.get('CLAUDE_CONFIG_DIR')) || (await $.env.get('HOME')) + '/.claude'}/taskoutfit/model`
    await $.fs.write(`${dir}/named`, '')
    return { text: 'taskoutfit: ordinary requests in a chat on Opus are answered by Sonnet, important ones by Opus. To switch this off: taskoutfit off model. This note appears once.' }
  })
}
