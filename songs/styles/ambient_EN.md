# Style guide: ambient

*Nederlandse versie (brontekst, leidend bij verschil): [ambient.md](ambient.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Atmosphere over rhythm. Long, evolving pads and drones; little or no drums.
- Slow change, lots of space, soft touch.
- A piece can feel like it has no clear bar; Patchkamer still counts in bars.

## Tempo and time signature

- 4/4 as a grid, tempo 50 to 90 BPM; often 60 to 72. If you don't want a pulse, leave out the drums.
- Swing: 0.

## Key and harmony

- Lydian, major pentatonic, dorian or minor. Few chord changes: 1 chord per 4 to 8 bars.
- Example C lydian (C3 = 48): Cmaj7 = 48 52 55 59, D = 50 54 57 (D major, lydian II), Fmaj7#11 = 53 57 60 64 + 59 (B) or Am7 = 57 60 64 67.
- Open fifths and sus chords (Csus2: 48 50 55, Csus4: 48 53 55).
- Example progression `Cmaj7 D Cmaj7 Am7` (48 52 55 59 / 50 54 57 / 48 52 55 59 / 57 60 64 67), each chord 4 bars.

## Rhythm

Usually no fixed drum pattern. If you want a soft pulse:

```
perc       o...............     (one soft beat per bar, vel 0.3)
shaker     ..g...g...g...g.     (vel 0.2)
```

- Use long loops (8 to 16 bars) with random elements: Wanderer `density` 0.3 and `gate` 1.2.
- Alternative: [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) with `steps` 32 and `pulses` 3 to let a click sound once every two bars.
- Microtiming and swing: not needed; `humT` 0.2 for an organic feel.

## Bass

- Sub-drone or root note (C2 = 36), note length 8 to 16 steps (half to a whole bar) or longer.
- Velocity 0.4 to 0.6, filtered low.
- Sometimes leave out the bass to give space.

## Chords and pads

- Long notes (4 to 16 steps, gate 1) with slow attack; two or three pads in different registers (48 / 60 / 72).
- Modulate the sound: [Swell](../../devices/modulators/Swell/AGENTS.md) or [Drift](../../devices/modulators/Drift/AGENTS.md) lets filter and volume move slowly.
- Use reverb with a long tail ([Room](../../devices/effects/Room/AGENTS.md)).

## Melody and lead

- Sparse: one note per bar or per two bars, from C major pentatonic (72 74 76 79 81), gate 1.5.
- Glassy bell sound, long delay.
- Generative: [Wanderer](../../devices/sequencers/Wanderer/AGENTS.md) in lydian, `density` 0.25, `mut` 0.15, `reps` 4.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 16 | one pad, then a second |
| Development 1 | 16 | third layer, low drone, filter opens |
| Middle | 32 | melody droplets, extra reverb |
| Development 2 | 16 | chord change, layers thinner at the same time |
| Outro | 16 | layers removed one by one |

Total 96 bars; at 64 BPM approximately 6 minutes.

## Dynamics and nuance

- Recognizable: long attack and release, slow filter movement, little velocity difference, a lot of silence.
- Common mistakes: too many notes; no modulation (sounds static); notes too short; a clear drum pattern (becomes a different style); hall too short.

## Matching devices, tunes and presets

- Synths: [Drone Synth](../../devices/synths/DroneSynth/AGENTS.md) (folders `Ambient`, `Drone`), [Layered Landscape](../../devices/synths/LayeredLandscape/AGENTS.md) (folder `Ambient`), [Mist](../../devices/synths/Mist/AGENTS.md) (folder `Ambient`), [Biotope](../../devices/synths/Biotope/AGENTS.md) (folders `Ambient`, `Nature`), [Celestial Mechanics](../../devices/synths/CelestialMechanics/AGENTS.md) (folder `Ambient`), [Paradox](../../devices/synths/Paradox/AGENTS.md) (folder `Ambient`), [Grain Cloud](../../devices/synths/GrainCloud/AGENTS.md) (folder `Ambient`).
- Sequencers: [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md) (folder `Ambient` in [chord-sequencer](../../presets/chord-sequencer.patchkamer-presets.json)), [Wanderer](../../devices/sequencers/Wanderer/AGENTS.md) (folder `Ambient and Slow` in [wanderer](../../presets/wanderer.patchkamer-presets.json)), [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) (folder `Ambient and Cinematic`), [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md) (folder `Long Notes & Pads`), [Pattern Playlist](../../devices/sequencers/PatternPlaylist/AGENTS.md) (folder `Ambient and Cinematic`).
- Modulation: [Swell](../../devices/modulators/Swell/AGENTS.md), [Drift](../../devices/modulators/Drift/AGENTS.md). Tunes: [drone-synth-styles](../../tunes/drone-synth-styles.patchkamer-tunes.json), [layered-landscape-styles](../../tunes/layered-landscape-styles.patchkamer-tunes.json), [mist-styles](../../tunes/mist-styles.patchkamer-tunes.json), [biotope-styles](../../tunes/biotope-styles.patchkamer-tunes.json).
- Effects: [Room](../../devices/effects/Room/AGENTS.md), [Chorus](../../devices/effects/Chorus/AGENTS.md), [Resonator](../../devices/effects/Resonator/AGENTS.md).

## Minimal starting setup

1. Chord Sequencer: track A `major` or `fifth`, `division: 8`, root 48, 1 chord per 4 bars; to Layered Landscape or Mist.
2. Second pad: Drone Synth on root 36 with one long note.
3. Wanderer (`lydian`, `density` 0.25) to a bell sound (Celestial Mechanics).
4. Swell on the pads, Room with a long hall.
5. Mixer, Master Chain, Speakers; BPM 64, no drums.

## Additional notes

- Write the chords out as long notes (`ln` 16 or more in Step Sequencer, `division: 8` in Chord Sequencer) and let the modulation do the work.
- Check that no step has velocity 0 and that all lists have the full length (see [MUSIC-THEORY](../MUSIC-THEORY.md#13-controlelijst)).
- End with a fading layer: the last note longer than the rest, no abrupt stop.
