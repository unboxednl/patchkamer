# Style guide: hip-hop

*Nederlandse versie (brontekst, leidend bij verschil): [hip-hop.md](hip-hop.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper. For trap drums see [trap](trap_EN.md), for the calmer variant [lo-fi](lo-fi_EN.md).

## Characteristics

- Heavy kick, hard snare on 2 and 4, swing on the hats, bass that follows the kick.
- A sample-like loop (chords, stab, keys) of 2 or 4 bars under a rhythmic vocal.
- Room for a singer or rapper: the middle of the mix stays clear.

## Tempo and time signature

- 4/4. Range 70 to 100 BPM (boom bap 85 to 95; half-time feel from 140+).
- Swing: 0.12 to 0.3. On hats and ghosts usually 0.2.

## Key and harmony

- Minor or dorian, often one or two chords or a short loop.
- Example C minor (C3 = 48): Cm7 = 48 51 55 58, Fm7 = 53 56 60 63, Abmaj7 = 56 60 63 67, Bb7 = 58 62 65 68.
- Progressions: `i7 iv7` (Cm7 Fm7), `i VI VII` (Cm Ab Bb: 48 51 55 / 56 60 63 / 58 62 65), `ii7 V7 i7`.
- Chord change every bar or every two bars; loop of 2 or 4 bars.

## Rhythm

Classic boom bap, one bar:

```
kick       X.....x...x.....     (step 0, 6, 10; vel 1.0 / 0.8 / 0.85)
snare      ....X.......X...     (step 4, 12; vel 1.0)
ghost snr  .......g.......g     (step 7 and 15; vel 0.3)
hat closed x.o.x.o.x.o.x.o.     (eighth notes; vel 0.7 / 0.45)
```

- Swing 0.2 on the hats; the snare slightly behind the grid (`mt` 0.03 step) for a heavy, laid-back feel.
- Bass figure (C2 = 36): `x.....x...x.....` (step 0, 6, 10), notes 36 36 39; gate 0.7 to 1; or a long sub note that glides.
- Fill: every 4 bars a short snare roll or an omitted kick.
- Variation: the hi-hat in the second bar of a two-bar loop different (open hat on step 14).

## Bass

- Sub or round bass, note number 24 to 40, long notes (gate 0.8 to 1.2) with glide.
- Follows the kick pattern; velocity 0.8 to 1.
- Keep the sub mono; light sidechain on the loop.

## Chords and pads

- Keys or strings as a loop, short or long notes; dusty, with filter (high frequencies cut).
- Chord on step 0, often with a stab on step 8 or 10.
- Keep the loop soft (vel 0.5 to 0.7) to leave room for the vocal.

## Melody and lead

- Short hook (3 to 5 notes) from minor pentatonic (C: 72 75 77 79 82), density 20 to 40 percent.
- Call and response with the vocal space; the hook stays silent while the rapper speaks (verse) and plays along in the chorus.
- A simple, repeated sequence of notes works better than a long melody.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 4 | loop and hats |
| Verse 1 | 16 | beat, bass, loop soft; room for the vocal |
| Chorus | 8 | extra layer, hook, strings |
| Verse 2 | 16 | like verse 1 with variation in the hats |
| Chorus | 8 | like before |
| Bridge | 8 | drums gone, loop only |
| Chorus | 8 | all layers |
| Outro | 4 | fading out |

Total 72 bars; at 90 BPM 3 minutes 12.

## Dynamics and nuance

- Recognizable: hard snare on 2 and 4, ghost snares, swinging hats, solid sub.
- Common mistakes: too little swing; too many layers in the verse; sub and kick that push each other out; a loop without variation.
- Velocity: kick 1.0, snare 1.0, hats 0.45 to 0.7, loop 0.5 to 0.7.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (folder `Hip-hop`, tunes `Boom Bap` and `Trap`), [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md) (folder `Hip-hop`), [Samplebank](../../devices/samplers/Samplebank/AGENTS.md) (folder `Hip-hop`).
- Bass: [Basic Mono](../../devices/synths/BasicMono/AGENTS.md) (folder `Hip-hop`), [Sub Line](../../devices/synths/SubLine/AGENTS.md) (folder `Hip-hop`), [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md) (folder `Hip-hop`), [Duofone](../../devices/synths/Duofone/AGENTS.md) (folder `Hip-hop`), [Patch Mono](../../devices/synths/PatchMono/AGENTS.md) (folder `Hip-hop`).
- Loops: [Four-Operator FM](../../devices/synths/FourOperatorFM/AGENTS.md) (folder `Hip-hop & Lo-fi`), [Patchbay Synth](../../devices/synths/PatchbaySynth/AGENTS.md) (folder `Hip-hop`), [Stage Keys](../../devices/synths/StageKeys/AGENTS.md).
- Sequencers: [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Hip-Hop & Chill`, preset `Boom Bap Classic`, [presets](../../presets/clip-arranger.patchkamer-presets.json)), [Pattern Playlist](../../devices/sequencers/PatternPlaylist/AGENTS.md) (folder `Hip-hop and Soul`, preset `Boom Bap Cipher`, [presets](../../presets/pattern-playlist.patchkamer-presets.json)), [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md).
- Effects: [Room](../../devices/effects/Room/AGENTS.md), [Filter](../../devices/effects/Filter/AGENTS.md), [Pump](../../devices/effects/Pump/AGENTS.md).

## Minimal starting setup

1. Drum Kit (folder `Hip-hop`, `Boom Bap`), BPM 90, swing 0.2.
2. Step Sequencer for the bass (note 36), to Basic Mono or Sub Line.
3. Chord Sequencer (track A, `minor7`, root 48) to Stage Keys or Four-Operator FM for the loop.
4. Filter and Room on the loop; light Pump on the loop.
5. Mixer, Master Chain, Speakers; leave room for a vocal.
