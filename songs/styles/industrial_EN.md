# Style guide: industrial

*Nederlandse versie (brontekst, leidend bij verschil): [industrial.md](industrial.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Hard, mechanical, raw. Metallic percussion, distorted bass, dissonant textures, noise.
- Marching, repetitive rhythm; little melody, lots of sound.
- Distortion and filter as an instrument.

## Tempo and time signature

- 4/4. Range 100 to 150 BPM; typically 120 to 135.
- Swing: 0. Tight, machine-like timing.

## Key and harmony

- Phrygian, locrian, whole tone or chromatic; tritone and minor second.
- Example E phrygian (E1 = 28): root note 28, minor second 29, tritone 34, fifth 35.
- Usually one root note, sometimes a cluster: E + F + Bb (52 53 58).
- Chord change at most 1 per 8 bars; dissonances stay in place.

## Rhythm

```
kick       X...X...X...X...     (hard, distorted; vel 1.0)
metal      ....X.......X...     (metal hit instead of snare; vel 0.95)
hat/noise  x.x.x.x.x.x.x.x.     (short noise bursts; vel 0.5)
perc       ..g..g..g..g..g.     (step 2, 5, 8, 11, 14; vel 0.35; different metal sound)
```

- March rhythm: kick on every beat, metal hit on 2 and 4, extra hits irregularly (step 7, 10).
- Bass figure (E1 = 28): `x.x.x.x.x.x.x.x.` or `x..x..x...x.....`, notes 28 28 29 28 34; gate 0.4 to 0.7; vel 0.8 to 1.
- Polyrhythm: a pattern of 7 or 5 steps against 16 for irregular percussion (Step Sequencer `len` 7).
- Microtiming: none; but a little randomness (`prob` 0.8) on the percussion for unease.
- Fill: noise roll or metal roll at 1/32 with velocity 0.5 → 1.0.

## Bass

- Distorted, mono bass; note range 24 to 48; short, hard-accented notes.
- Distortion (Grit) with high drive; filter with resonance.
- Sidechain: Pump so the kick cuts through.

## Chords and pads

- Drones and clusters: long notes (16 steps+) on E, F, Bb (52 53 58), vel 0.5 to 0.7.
- Metallic pads and noise; slowly moving filter.
- No sweet chords; no reverb tail without a reason.

## Melody and lead

- Sparse: short ostinatos of 2 to 4 notes (E F E Bb: 64 65 64 70), mechanically repeated.
- Lead distorted; no vibrato.
- Density 20 to 40 percent; sometimes just a single scream-or-siren line.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 8 | drone and noise |
| Build-up | 8 | kick, metal added |
| Main section | 32 | all layers; a new element every 8 bars |
| Break | 8 | only drone, noise and a single hit |
| Main section 2 | 32 | harder, extra distortion |
| Outro | 8 | layers removed, silence |

Total 96 bars; at 128 BPM approximately 3 minutes.

## Dynamics and nuance

- Recognizable: hardness, repetition, distortion, dissonance, sudden silence.
- Common mistakes: too much melody; soft velocity; reverb everywhere; resolved chords; no contrast between section and break.
- Keep it low and hard; mix mono below 120 Hz.

## Matching devices, tunes and presets

- Percussion and bass: [Foundry](../../devices/synths/Foundry/AGENTS.md) (folders `Industrial`, `Metal Percussion`), [Dissonant Cluster](../../devices/synths/DissonantCluster/AGENTS.md) (folder `Industrial`), [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md) (folder `Industrial`), [Click Synth](../../devices/drums/ClickSynth/AGENTS.md) (folder `Industrial`), [Pulse Drums](../../devices/drums/PulseDrums/AGENTS.md) (folder `Hard Techno`).
- Drones and textures: [Drone Synth](../../devices/synths/DroneSynth/AGENTS.md) (folder `Industrial`), [Paradox](../../devices/synths/Paradox/AGENTS.md) (folder `Industrial`), [Layered Landscape](../../devices/synths/LayeredLandscape/AGENTS.md) (folder `Industrial`).
- Sequencers: [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md) (`len` 7 for polyrhythm), [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) (folder `Odd Meters and Polymeters`), [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Electronic Dance`).
- Effects: [Grit](../../devices/effects/Grit/AGENTS.md), [Frequency Shifter](../../devices/effects/FrequencyShifter/AGENTS.md), [Resonator](../../devices/effects/Resonator/AGENTS.md), [Pump](../../devices/effects/Pump/AGENTS.md).

## Minimal starting setup

1. Pulse Drums (folder `Hard Techno`) or Foundry (`Metal Percussion`); BPM 128, swing 0.
2. Step Sequencer: bass (note 28) to Acid Stepper or Low Bass, with Grit.
3. Drone Synth (folder `Industrial`) for a long note E1 or a cluster.
4. Euclidean Rhythms (folder `Odd Meters and Polymeters`) for irregular percussion.
5. Pump on bass and drone; Mixer, Master Chain, Speakers.

## Additional notes

- Put distortion on bass and percussion, not on the whole mix.
- Use one new element per section (extra hit, new texture) and leave the rest as is.
- Check that the breaks are really empty: only drone and noise.
