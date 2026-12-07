# Style guide: reggae and dub

*Nederlandse versie (brontekst, leidend bij verschil): [reggae-dub.md](reggae-dub.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Reggae: offbeat chords (skank), deep, melodic bass, drums with emphasis on beat 3 (one drop).
- Dub: the same basis but with lots of echo, hall and dropping-out layers; mixing as an instrument.
- Spacious, relaxed, lots of air.

## Tempo and time signature

- 4/4 (felt in two). Reggae 65 to 85 BPM (one drop often around 70), steppers 120 to 140, dub 60 to 80.
- Swing: 0.15 to 0.3 on the eighths; the offbeat is delayed slightly.

## Key and harmony

- Minor or major with simple chords; often two chords or a short cycle.
- Example A minor (A2 = 45): Am = 57 60 64, Dm = 50 53 57, G = 55 59 62; `i iv` or `i VII` (Am G: 57 60 64 / 55 59 62).
- Major: `I IV` (C F) or `I vi ii V` (C Am Dm G).
- Chord 1 or 2 bars per change; dub often stays on one chord.

## Rhythm

One drop (the kick coincides with the snare on beat 3):

```
kick       ........X.......     (step 8; vel 1.0)
snare/rim  ........x.......     (step 8; rim vel 0.8)
hat closed x.x.x.x.x.x.x.x.     (eighth notes; vel 0.6; with swing)
```

Steppers (kick on every beat):

```
kick       X...X...X...X...
snare      ........x.......
hat open   ..o...o...o...o.
```

- Skank (chords on the offbeat): `..x...x...x...x.` (steps 2, 6, 10, 14), gate 0.2 to 0.35, vel 0.6 to 0.85.
- Bass figure (A1 = 33): long, melodic notes, e.g. `x.....x.x.......` with notes 33 36 40 (A C E), gate 0.8, accent on beat 1.
- Fill: tom or snare roll at 1/16 in the last bar of 4; in dub the fill is often replaced with silence via delay.
- Microtiming: skank and hats 0.03 to 0.08 step behind the grid; swing 0.2.

## Bass

- Round, deep; note range 24 to 45; long notes (gate 0.8 to 1) with sub weight.
- Melodic line between root note, fifth and octave; lots of rest (50 percent of the steps).
- Sidechain not needed; let the bass come out above the kick.

## Chords and pads

- Skank: organ or piano on the offbeat, short notes, chord Am (57 60 64).
- Bubble organ: alternating eighth notes on steps 0, 2, 4... with velocity pattern 0.6 / 0.8.
- Echo on the skank: delay at 3/16 (dotted eighth) or 1/8, feedback 40 to 60 percent.

## Melody and lead

- Simple, singable line; melodica- or flute-like. Long notes (gate 1.2), lots of space.
- Minor pentatonic (A: 69 72 74 76 79), density 20 to 40 percent.
- In dub: the lead is used for short echo fragments.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 8 | drums and bass, then skank |
| Verse | 16 | all layers |
| Chorus | 8 | extra organ/melody |
| Dub section | 16 | drums, bass; skank and melody through delay; layers drop out and return |
| Verse | 16 | like before |
| Outro | 8 | winding down, reverb tail remains |

Total 72 bars; at 72 BPM approximately 4 minutes.

## Dynamics and nuance

- Recognizable: offbeat chords, kick/snare on beat 3, melodic bass, lots of echo.
- Common mistakes: skank on the beat instead of the offbeat; too busy; too little space; echo on the kick; bass that isn't melodic.
- Dub: automate sends (echo) and channel mute for "mixing as an instrument."

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (folders `Hip-hop` and `Funk & disco`; reggae is not a separate folder, build the pattern yourself or use [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md), folder `Dub & Reggae` in [euclidean-rhythms](../../presets/euclidean-rhythms.patchkamer-presets.json)), [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md) (folder `Dub`), [Samplebank](../../devices/samplers/Samplebank/AGENTS.md) (folder `Dub`).
- Bass: [Basic Mono](../../devices/synths/BasicMono/AGENTS.md) (folder `Dub`), [Low Bass](../../devices/synths/LowBass/AGENTS.md) (folder `Dub`), [Sub Line](../../devices/synths/SubLine/AGENTS.md) (folder `Dub`), [Patch Mono](../../devices/synths/PatchMono/AGENTS.md) (folder `Dub`), [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md) (folder `Dub`).
- Organ and skank: [Stage Keys](../../devices/synths/StageKeys/AGENTS.md) (folder `Reggae`).
- Melodica and flute: [Woodwinds](../../devices/synths/Woodwinds/AGENTS.md) (folders `Flute`, `Pan Flute`) for a melodica-like lead.
- Sequencers: [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Reggae & World`, presets `Reggae One Drop` and `Roots Dub Echoes`), [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md), [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md).
- Effects: [Room](../../devices/effects/Room/AGENTS.md) (delay and hall), [Filter](../../devices/effects/Filter/AGENTS.md), [Tremolo](../../devices/effects/Tremolo/AGENTS.md).

## Minimal starting setup

1. Euclidean Rhythms (folder `Dub & Reggae`) or Drum Kit; BPM 72, swing 0.2.
2. Step Sequencer: bass (note 33, long notes) to Basic Mono or Low Bass.
3. Chord Sequencer: track A `minor`, `division: 1`, `steps` on the offbeat, to Stage Keys (folder `Reggae`).
4. Room with delay feedback on the skank; filter sweep on the bass in the dub section.
5. Mixer (sends) and mute automation; Master Chain, Speakers.
