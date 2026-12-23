// The module that picks the model, run by Claude Code's own test kit: claude plugin test .
import { expect, mock, test } from 'claude-code/testing'

const usage = { inputTokens: 1, outputTokens: 1, cacheReadInputTokens: 0, cacheCreationInputTokens: 0 }

// files: what is on disk; fails: the models that give no answer. Returns the models that were asked, in order.
const setup = (on: any, files: Record<string, string>, fails: string[] = []) => {
  const asked: string[] = []
  mock.env(on, { CLAUDE_CONFIG_DIR: '/conf' })
  on('session.id', () => ({ value: 'chat' }))
  on('ui.status', () => ({ value: undefined }))
  on('fs.read', (_: any, e: any) => {
    const name = Object.keys(files).find(f => e.path.endsWith(f))
    return name ? { value: files[name] } : { deny: 'no such file' }
  })
  on('fs.write', (_: any, e: any) => {
    files[e.path.split('/').slice(-2).join('/')] = e.text ?? e.content ?? ''
    return { value: undefined }
  })
  on('turn.complete', () => ({ text: '' }))
  on('turn.step', async function* (_: any, e: any) {
    asked.push(e.model)
    const ok = !fails.includes(e.model)
    if (ok) yield { kind: 'text', index: 0, text: 'ok' }
    return { turnId: e.turnId, index: e.index, answer: ok ? 'ok' : '', toolUses: [], stopReason: ok ? 'end_turn' : null, usage: ok ? { ...usage, model: e.model } : null }
  })
  return asked
}
const ask = async ($: any, model: string, more = {}) => {
  const stream = $.turn.step({ turnId: 't', index: 0, model, messageCount: 1, ...more })
  let part = await stream.next()
  while (part.done !== true) part = await stream.next()
  return part.value
}

const models = { fable: 'claude-fable-x', opus: 'claude-opus-x', sonnet: 'claude-sonnet-x', haiku: 'claude-haiku-x' }

test('each kind of request goes to the right model, never above the one of the chat', async ($, on) => {
  const { fable, opus, sonnet, haiku } = models
  const files: Record<string, string> = {}
  const asked = setup(on, files)
  for (const chat of [fable, opus, sonnet, haiku])  // downwards, so that none counts as chosen during the chat
    for (const need of ['simple', 'ordinary', 'important', 'hardest', '']) {
      files['model/chat'] = need
      await ask($, chat)
    }
  expect(asked).toEqual([
    'sonnet', 'sonnet', 'opus', fable, fable,
    'sonnet', 'sonnet', opus, opus, opus,
    'haiku', sonnet, sonnet, sonnet, sonnet,
    haiku, haiku, haiku, haiku, haiku,
  ])
  expect(files['model/chat.on']).toBe('haiku')
})

test('without a decision, on an unknown model and for the agents nothing changes', async ($, on) => {
  const files: Record<string, string> = {}
  const asked = setup(on, files)
  await ask($, models.opus)
  files['model/chat'] = 'simple'
  await ask($, models.opus, { agentId: 'a' })
  await ask($, 'another-model')
  expect(asked).toEqual([models.opus, models.opus, 'another-model'])
})

test('a more capable model chosen by the person during the chat stays', async ($, on) => {
  const files = { 'model/chat': 'ordinary' }
  const asked = setup(on, files)
  await ask($, models.sonnet)
  await ask($, models.fable)
  expect(files['model/chat']).toBe('own')
  expect(asked).toEqual([models.sonnet, models.fable])
})

test('if the other model gives no answer, the model of the chat answers this and the next request', async ($, on) => {
  const asked = setup(on, { 'model/chat': 'important' }, ['opus'])
  const result = await ask($, models.fable)
  await ask($, models.fable)
  expect(result.answer).toBe('ok')
  expect(asked).toEqual(['opus', models.fable, models.fable])
})

test('the note about the change appears once', async ($, on) => {
  setup(on, { 'model/chat': 'ordinary' })
  const end = () => $.turn.complete({ turnId: 't', reason: 'answer', answer: 'ok', durationMs: 0, isAborted: false })
  await ask($, models.opus)
  expect((await end()).text).toContain('taskoutfit off model')
  await ask($, models.opus)
  expect((await end()).text).toBe('')
})
