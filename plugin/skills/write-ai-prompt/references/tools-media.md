# Pictures, video, voice, music

Checked against the official page named, 2026-12-22, unless marked otherwise.

## Pictures
Order: what it is and what for → main subject → action and pose → place → composition and free space → light → colours and materials → style or camera → exact text → frame format. Connected phrases, not keywords. Name what is visible: material, texture, direction of light. One scene, one style, one main light.

| Tool | What matters | Source |
|---|---|---|
| Gemini | Start with create, generate or draw and say what the picture is for. State the unwanted positively: "empty street", not "no cars". Text in quotes, describe the lettering. The exact number of pictures is not always kept | [Image generation](https://aistudio.google.com/docs/image-generation.md) |
| ChatGPT | Scene, subject, details, limits. Ask for realism directly: "photorealistic". Exact text in quotes, its place, and "no other text". Give each attached picture a role | [Prompting guide](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide) |
| Midjourney | A short vivid description, parameters at the very end: `--ar`, `--raw`, `--s`. From search results, the page was not opened | [Documentation](https://docs.midjourney.com) |
| FLUX | Subject, place, style, light, composition. Refer to attachments as "image 1", "image 2" | [Prompting](https://docs.bfl.ai/guides/prompting_summary.md) |

Do not add celebrities, other companies' logos or characters on your own.

## Editing a picture
Describe only the change: `Using the attached image, change only [what] to [what]. Keep everything else exactly the same: [face, pose, light, background, text, framing].` List what breaks most often. Fit the edit into the scene: light, shadow, perspective. One edit at a time, from the last good result.

## Video
Order: shot and camera movement → who does what → place → light and style → events by seconds → sound. One main action per clip, one camera move. From a picture, describe only the motion.

| Tool | What matters | Source |
|---|---|---|
| Gemini | Short clips, a paid plan. For one shot write "in a single continuous shot, no scene cuts". Time in plain words: "at 3 seconds…". Describe sound; switch off the rest: "No dialogue" | [Omni](https://aistudio.google.com/docs/omni.md#prompt-guide) |
| Kling | Several shots in one clip: list them with lengths. Tie each line to a character, name language and accent | [Guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide) |
| Runway | Camera, subject and action, place, details; positive wording only. From search results, the page was not opened | [Help](https://help.runwayml.com) |
| Luma | Plain language; for edits name the exact change. The guide is from 2024 and may be out of date | [Best practices](https://lumalabs.ai/learning-hub/best-practices) |

A film longer than the tool's limit: a storyboard first, then a prompt per clip with the same description of the hero and light.

## Voice
The text is read literally: keep directions apart from words, write numbers, dates and abbreviations out.

| Tool | What matters | Source |
|---|---|---|
| Gemini | Manner in a short phrase: "casual, friendly". Sounds in angle brackets: `<short pause>`, `<sigh>`. Age and sex come from the choice of voice | [Speech generation](https://aistudio.google.com/docs/speech-generation.md#prompting-guide) |
| ElevenLabs | Tags in square brackets: `[whispers]`, `[sighs]`. The manner should suit the chosen voice | [Best practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices.md) |

## Music
Genre, then era or place, instruments, mood, tempo (BPM), structure `[Intro] [Verse] [Chorus]`, voice; words under `Lyrics:`. No vocals needed: "instrumental". Do not imitate living artists, describe the sound. Source: [Lyria](https://aistudio.google.com/docs/lyria-prompt-guide.md).
