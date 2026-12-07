# Writing sound-effect prompts

Model: Small SFX (`sfx`). Prompts are English.

## Structure
Write it like a line in a sound-library catalogue, not a story. Describe three things, in this order:

1. **Source**: what makes the sound and what it is made of (`heavy steel door`, `glass bottle`, `small servo motor`).
2. **Action**: how it is triggered, how hard, how long (`slammed shut, fast decay`, `single soft tap`, `slow 4-second creak`).
3. **Recording**: mic and room (`close mic`, `distant`, `small dead room`, `large hall reverb`, `clean recording`).

Start with `TrackType: SFX.` — the official guide says this gives more sensible sound effects.

## Rules
- One sound event per prompt. Make a list of separate prompts for "door opens, then alarm".
- Continuous sounds (footsteps, rain, engine hum): say `single` for one hit or `loop` / `continuous` for a bed.
- Ask for 1–2 seconds more than you need; post-processing trims the silence.
- Avoid music words (melody, chord, song) — they pull the result towards music.
- Avoid emotions and stories ("a scary moment when…"); describe what you would hear.

## Examples
```
TrackType: SFX. Sci-fi sliding door opening, short pneumatic hiss and smooth electric servo whir, close mic, clean recording
TrackType: SFX. Single footstep of a heavy space boot on a metal grate floor, close mic, clean recording
TrackType: SFX. Airlock depressurisation, loud pressurised air release then fading hiss, distant room tone, clean recording
TrackType: SFX. Ice cubes rattling in a metal cocktail shaker, three fast shakes, close mic, dry room
TrackType: SFX. Small wooden treasure chest lid opening with a creaky hinge, single, close mic, clean recording
TrackType: SFX. Retro arcade coin pickup, short bright synth blip, clean digital recording
```

Official guide: https://github.com/Stability-AI/stable-audio-3/blob/main/docs/guides/prompting.md
