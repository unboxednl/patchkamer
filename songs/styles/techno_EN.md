# Style guide: techno

*Nederlandse versie (brontekst, leidend bij verschil): [techno.md](techno.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Hypnotic, repetitive, mechanical. Little harmony, lots of sound and rhythm.
- A fixed kick on every beat (four on the floor), hats on the offbeat, a bass that complements the kick.
- Change lies in filter, velocity and switching layers on and off, not in chords.
- Melody is minimal: one or two motifs of 2 to 5 notes.

## Tempo and time signature

- 4/4. Range 124 to 140 BPM; peak-time around 128 to 134, hard techno 140 to 150 (the host goes up to 200 BPM).
- Swing: 0 to 0.08. Straight is the norm; a bit of swing (0.1 to 0.15) only on hats or percussion.

## Key and harmony

- Usually minor or phrygian/dorian on a single root note; often just one chord or a pedal.
- Example A minor: root note A (A1 = 33, A2 = 45), pad or stab on Am (57 60 64), possibly a second chord G (55 59 62) or F (53 57 60) every 4 bars.
- Progression `i VII` (Am G) or `i bII` (Am Bb, phrygian: 57 60 64 / 58 62 65) for extra darkness.
- Keep chords short (stab, 1/16 to 1/8) and with a lot of space in between.

## Rhythm

Bar in 1/16 (step 0 to 15). Four on the floor, offbeat open hat, backbeat clap:

```
kick       X...X...X...X...      (steps 0,4,8,12; vel 1.0 / 0.95)
clap       ....X.......X...      (steps 4,12; vel 0.85)
hat closed o.o.o.o.o.o.o.o.      (eighth notes, vel 0.45)
hat open   ..X...X...X...X.      (offbeat open hat, vel 0.8; gate short)
rim        ...g..g...g..g..      (ghost, vel 0.3)
```

Variant with continuous sixteenth notes (hypnotic, vel varies 0.4 to 0.7):

```
hat closed xoxoxoxoxoxoxoxo      (x 0.65 / o 0.4)
perc       ..g..g..g..g..g.      (vel 0.3; different sound)
```

- Bass figures (A1 = 33, 16 steps): rolling bass `.xx.xx.xx.xx.xx.` (all between the kicks, vel 0.8; note 33), or offbeat bass `..x...x...x...x.` (steps 2,6,10,14 on note 33, gate 0.5).
- Microtiming: keep the kick on the grid; shift the clap or rim at most 0.05 step (`mt` in Step Sequencer) for a slight friction. Humanize `humV` 0.05 to 0.1 on hats is enough.
- Variation: every 4 bars a different ghost row; every 8 bars a fill (snare/clap roll at 1/32 with rising velocity) in the last bar.

## Bass

- Mono, low: note number 28 to 40 (E1 to E2). One root note, sometimes an octave or minor third above.
- Two common patterns: rolling (every sixteenth between the kicks) or offbeat (steps 2, 6, 10, 14).
- Gate 0.4 to 0.6; velocity 0.7 to 0.9; accent 1.0 on the first note of the bar.
- Don't let the kick and bass share the lowest frequencies at the same time: [Pump](../../devices/effects/Pump/AGENTS.md) on the bass, triggered by the kick.

## Chords and pads

- Stab: short chord (Am 57 60 64) on step 3, 7 or 10 (off-grid), gate 0.25 to 0.4, vel 0.6 to 0.8, with a lot of delay/reverb ([Room](../../devices/effects/Room/AGENTS.md)).
- Pad or drone: one long note per 4 to 8 bars (Am: 45 + 57), vel 0.4 to 0.5, filtered low; let the filter move slowly with an LFO or Multi-Segment Envelope.
- Don't use dense chord changes; let the chord sit for 4 bars.

## Melody and lead

- Short motif of 3 to 5 notes from minor pentatonic (A: 57 60 62 64 67), rhythmically syncopated, for example steps 0, 3, 6, 10 (`x..x..x...x.....`).
- Repeat for 4 bars, then change one note. Density 20 to 40 percent of the steps.
- An acid-like line works too: 16 steps, notes 33 and 45 with slide and accent (see [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md)).

## Arrangement and song structure

Sections in bars (total approximately 128 bars, 7 to 8 minutes at 130 BPM; 96 bars for a shorter version):

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 16 | kick, then hats after 8 bars; no bass |
| Build-up 1 | 16 | bass added, clap added after 8 bars; stab creeps in |
| Main section 1 | 32 | all layers; a small change every 8 bars |
| Break | 16 | kick, bass and hats removed; pad and stab remain; riser in the last 4 bars |
| Main section 2 | 32 | back with all layers, extra percussion, filter open |
| Outro | 16 | layers removed one by one, kick last |

Every 8 bars something changes; transitions via a filter movement, a snare/clap roll or a beat of silence.

## Dynamics and nuance

- Recognizable: constant kick at 1.0, small velocity differences on the hats, filter movements over 8 to 32 bars.
- Common mistakes: too many chord changes; a lead that plays continuously; hats without velocity variation; kick and bass that both have sub energy without sidechain; no break, so the drop (return) has no effect.
- Keep the mix mono below 120 Hz, wide above.

## Matching devices, tunes and presets

- Drums: [Pulse Drums](../../devices/drums/PulseDrums/AGENTS.md) (techno workstation), tunes in [pulse-drums-techno](../../tunes/pulse-drums-techno.patchkamer-tunes.json), folders `Techno`, `Minimal`, `Peak Time`, `Hard Techno`, `Dub Techno`, `Acid`. Alternative [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) with folder `Techno` in [drum-kit-styles](../../tunes/drum-kit-styles.patchkamer-tunes.json).
- Bass: [Low Bass](../../devices/synths/LowBass/AGENTS.md) (folder `Techno & House` in [low-bass-styles](../../tunes/low-bass-styles.patchkamer-tunes.json)), [Sub Line](../../devices/synths/SubLine/AGENTS.md) (folder `Techno`), [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md) (folder `Techno`).
- Stabs and pads: [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (folders `Techno`, `Dub Techno`), [Drone Synth](../../devices/synths/DroneSynth/AGENTS.md) (folder `Techno`).
- Sequencers: [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md), presets in [euclidean-rhythms](../../presets/euclidean-rhythms.patchkamer-presets.json), folder `Techno` and `Melodic (notes)`. [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md) in [step-sequencer](../../presets/step-sequencer.patchkamer-presets.json), folders `Bass Lines` and `Drum Triggers`. [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) in [clip-arranger](../../presets/clip-arranger.patchkamer-presets.json), folder `Electronic Dance` (it contains a techno starting point).
- Effects: [Pump](../../devices/effects/Pump/AGENTS.md), [Room](../../devices/effects/Room/AGENTS.md), [Grit](../../devices/effects/Grit/AGENTS.md). Mastering: [Master Director](../../devices/mastering/MasterDirector/AGENTS.md) has a techno style; presets in [master-chain](../../presets/master-chain.patchkamer-presets.json) under `Club`.

## Minimal starting setup

1. A drum machine (Pulse Drums) with a techno tune, playing along to the clock.
2. A Step Sequencer (bass, `len` 16, note 33, rolling pattern) to Low Bass.
3. A Chord Sequencer or Step Sequencer for a stab, to Chord Poly, with Room behind it.
4. A Pump on the bass, triggered by the kick.
5. Everything via a Mixer to Master Chain and Speakers; BPM 130, swing 0.
6. Add layers according to the sections above.
