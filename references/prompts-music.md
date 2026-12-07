# Writing music prompts

Models: Small music (`music`, up to 2 minutes) and Medium (`--model medium`, up to 6 min 20 s, better structure, larger and slower). Prompts are English.

## Structure
Start with `TrackType: Music, VocalType: Instrumental.` (the official guide says this gives higher quality, more coherent music). Then:

1. **Genre / style**: `lo-fi hip hop`, `epic orchestral`, `8-bit chiptune`, `synthwave`, `ambient`.
2. **Purpose and mood**: `title screen`, `exploration`, `boss fight`, `victory fanfare`; `calm`, `tense`, `triumphant`.
3. **Instruments and how they sound**: `warm electric piano`, `pounding taiko drums`, `distorted electric guitar`, `square wave lead`.
4. **Tempo last**: `90 BPM`. Slow 70–90, action 140–160.

## Vocals and lyrics
The models do not produce intelligible vocals. Words in the prompt are not sung as written (Medium may add a voice that sings something else; Small ignores them). Chinese lyrics do not work. Vocals are fine as a texture: `wordless choir chant`, `hummed vocal pads`.

## Length
Pick a length that fits the cue: stingers and fanfares 5–10 s, loops 30–60 s, full tracks 1–2 min. Over 120 s needs Medium.

## Game cue examples
```
TrackType: Music, VocalType: Instrumental. Calm ambient synth title screen music for a sci-fi exploration game, soft pads, slow arpeggio, spacious reverb, 90 BPM
TrackType: Music, VocalType: Instrumental. Relaxed lo-fi exploration music for a cozy game, warm electric piano, light brushed drums, mellow bass, 85 BPM
TrackType: Music, VocalType: Instrumental. Energetic action battle music, driving drums, distorted electric guitar riffs, synth bass, tense and fast, 150 BPM
TrackType: Music, VocalType: Instrumental. Epic orchestral boss fight music, pounding taiko drums, aggressive brass, fast staccato strings, choir pads, dark and intense, 160 BPM
TrackType: Music, VocalType: Instrumental. Upbeat 8-bit chiptune level music, square wave lead melody, triangle bass, noise drums, retro arcade, 140 BPM
TrackType: Music, VocalType: Instrumental. Short triumphant victory fanfare, bright brass and strings, celebratory, 120 BPM
```

Official guide: https://github.com/Stability-AI/stable-audio-3/blob/main/docs/guides/prompting.md
