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

test('an ordinary request in a chat on Opus goes to Sonnet', async ($, on) => {
  const asked = setup(on, { 'model/chat': 'sonnet' })
  await ask($, 'claude-opus-x')
  expect(asked).toEqual(['sonnet'])
})

test('without a decision, or with an important request, the model stays', async ($, on) => {
  const files: Record<string, string> = {}
  const asked = setup(on, files)
  await ask($, 'claude-opus-x')
  files['model/chat'] = 'opus'
  await ask($, 'claude-opus-x')
  expect(asked).toEqual(['claude-opus-x', 'claude-opus-x'])
})

test('other models and the agents are left alone', async ($, on) => {
  const asked = setup(on, { 'model/chat': 'sonnet' })
  await ask($, 'claude-opus-x', { agentId: 'a' })
  await ask($, 'claude-haiku-x')
  expect(asked).toEqual(['claude-opus-x', 'claude-haiku-x'])
})

test('Opus chosen by the person during the chat stays', async ($, on) => {
  const files = { 'model/chat': 'sonnet' }
  const asked = setup(on, files)
  await ask($, 'claude-sonnet-x')
  await ask($, 'claude-opus-x')
  expect(files['model/chat']).toBe('own')
  expect(asked).toEqual(['claude-sonnet-x', 'claude-opus-x'])
})

test('if Sonnet gives no answer, Opus answers this and the next request', async ($, on) => {
  const asked = setup(on, { 'model/chat': 'sonnet' }, ['sonnet'])
  const result = await ask($, 'claude-opus-x')
  await ask($, 'claude-opus-x')
  expect(result.answer).toBe('ok')
  expect(asked).toEqual(['sonnet', 'claude-opus-x', 'claude-opus-x'])
})

test('the note about the change appears once', async ($, on) => {
  setup(on, { 'model/chat': 'sonnet' })
  const end = () => $.turn.complete({ turnId: 't', reason: 'answer', answer: 'ok', durationMs: 0, isAborted: false })
  await ask($, 'claude-opus-x')
  expect((await end()).text).toContain('taskoutfit off model')
  await ask($, 'claude-opus-x')
  expect((await end()).text).toBe('')
})
