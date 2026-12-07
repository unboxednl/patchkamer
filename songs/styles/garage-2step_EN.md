# Style guide: garage and 2-step

*Nederlandse versie (brontekst, leidend bij verschil): [garage-2step.md](garage-2step.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Broken, swinging dance music: the kick doesn't hit on every beat, the hats shuffle.
- Chopped vocal or chord stabs, round sub bass, warm chords.
- Light-footed and sensual; space between the hits.

## Tempo and time signature

- 4/4. Range 128 to 140 BPM; typically 130 to 134.
- Swing: 0.2 to 0.33 on hats and percussion; kick and snare straight.

## Key and harmony

- Minor or dorian with jazzy chords (m7, m9, maj7).
- Example D minor (D3 = 50): Dm7 = 50 53 57 60, Bbmaj7 = 46 50 53 57, Fmaj7 = 53 57 60 64, Cmaj7 = 48 52 55 59.
- Progressions: `i7 VI maj7 III maj7 VII` (Dm7 Bbmaj7 Fmaj7 C: 50 53 57 60 / 46 50 53 57 / 53 57 60 64 / 48 52 55), or `i7 iv7` (Dm7 Gm7).
- Chord 1 or 2 bars; cycle of 4 or 8 bars.

## Rhythm

Classic 2-step:

```
kick       X.........x.....     (steps 0 and 10; vel 1.0 / 0.8)
snare/clap ....X.......X...     (steps 4 and 12; vel 0.9)
hat closed x.x.x.x.x.x.x.x.     (eighth notes; vel 0.6; with swing 0.3)
hat open   ......o.......o.     (steps 6 and 14; vel 0.5)
ghost snr  ...g.....g...g.g     (steps 3, 9, 13, 15; vel 0.3)
```

- Shuffling hats: shift every second sixteenth with swing 0.25 to 0.33; leave out some hats for irregularity.
- Bass figure (D1 = 26): `x.....x...x.....` (steps 0, 6, 10), notes 26 26 33 (root note, fifth), gate 0.6; or slides between notes.
- Microtiming: kick and snare tight, ghosts and hats slightly late.
- Fill: 1/32 tom roll or snare roll in the last bar of 8; or a silence of one beat.

## Bass

- Round sub, sine or triangle; note range 24 to 45; short to medium-length notes (gate 0.5 to 0.8).
- Bouncy rhythm, root note with octave and fifth, occasionally a slide.
- Velocity 0.75 to 0.95; accent on step 0.

## Chords and pads

- Chopped chord stabs on steps 0, 3, 6, 10 (`x..x..x...x.....`), gate 0.25 to 0.4, vel 0.6 to 0.85.
- Warm pad (Dm9: 50 53 57 60 64) in long notes under the stab, vel 0.4.
- Vocal chops: short notes (gate 0.3) on a single pitch per bar.

## Melody and lead

- Short motifs of 3 to 5 notes from D dorian (D5 = 74: 74 77 79 81 84), syncopated.
- Density 30 to 50 percent; call and response with the stab.
- A jump of a fifth or octave on the first note gives character.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 8 | hats, pad, stab |
| Build-up | 8 | bass, kick and snare added |
| Main section A | 16 | all layers; variation in the hats every 4 bars |
| Break | 8 | drums removed, pad and melody |
| Main section B | 16 | extra vocal chops, bass higher |
| Outro | 8 | wind down |

Total 64 bars; at 132 BPM approximately 1 minute 56.

## Dynamics and nuance

- Recognizable: kick on steps 0 and 10, shuffling hats, ghost snares, round sub.
- Common mistakes: kick on every beat (becomes house); hats without swing; too much busyness in the bass; stabs too long; drums too heavy.
- Velocity variation on hats: 0.35 to 0.7.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (folder `Drum & Bass`, tune `Two-Step`), [Pulse Drums](../../devices/drums/PulseDrums/AGENTS.md) (folder `Breaks`, tune `Two-Step`), [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) (folder `Drum & Bass and Breakbeat`, preset `Two-Step Break`).
- Bass: [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md) (folder `Garage`, `Two-Step Bass`), [Low Bass](../../devices/synths/LowBass/AGENTS.md) (folder `Garage`).
- Chords: [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (folder `Garage`, `Garage Stab`), [Poly Chorus](../../devices/synths/PolyChorus/AGENTS.md) (folder `Deep House`), [Stage Keys](../../devices/synths/StageKeys/AGENTS.md).
- Sequencers: [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md) (folder `Deep House` in [chord-sequencer](../../presets/chord-sequencer.patchkamer-presets.json)), [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md), [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (ready-made setup "UK Garage 2-Step", folder `Bass Music` in [clip-arranger](../../presets/clip-arranger.patchkamer-presets.json)).
- Effects: [Room](../../devices/effects/Room/AGENTS.md), [Pump](../../devices/effects/Pump/AGENTS.md).

## Minimal starting setup

1. Drum Kit (tune `Two-Step`), BPM 132, swing 0.28.
2. Step Sequencer: bass (note 26, pattern steps 0, 6, 10), to Acid Stepper or Low Bass.
3. Chord Sequencer: track A `minor7` (root 50), `division: 1`, stab pattern, to Chord Poly (folder `Garage`).
4. Room on the stab; light Pump on the pad.
5. Mixer, Master Chain, Speakers.
