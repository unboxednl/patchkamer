# Style guide: dark ambient

*Nederlandse versie (brontekst, leidend bij verschil): [dark-ambient.md](dark-ambient.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper. Also read [ambient](ambient.md): dark ambient is the same approach with a different color.

## Characteristics

- Dark, ominous, empty. Low drones, dissonant clusters, metallic or hollow textures.
- Very slow development; space and silence are part of the music.
- No or hardly any rhythm; if there is a pulse, it's a slow, deep hit.

## Tempo and time signature

- 4/4 as a grid, tempo 40 to 70 BPM; often 50 to 60. Long loops of 16 to 64 bars.
- Swing: 0.

## Key and harmony

- Phrygian, locrian, harmonic minor or whole tone; tritone and minor second as tension.
- Example E phrygian (E2 = 40): E F G A B C D = 40 41 43 45 47 48 50; chord Em (52 55 59) with F above it (53 57 60) is a cluster effect.
- Drone on a root note (E1 = 28) with a second voice on the b2 (F2 = 41) or tritone (Bb2 = 46).
- Chord change at most 1 per 8 to 16 bars.

## Rhythm

No fixed drum pattern. Optional soft, deep pulse:

```
hit        X...............     (one low hit per bar; vel 0.6)
metal      ..........g.....     (step 10; vel 0.25; irregular)
```

- Use [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) with `steps` 32, `pulses` 1 to 3 and `prob` 0.6 for irregular hits.
- Microtiming: `humT` 0.3 or higher; large velocity differences (0.2 to 0.7).

## Bass

- Sub drone, note number 24 to 40; gate 1, notes of 16 to 64 steps.
- Change the pitch at most a semitone or minor third per 8 bars.
- Velocity 0.5 to 0.7; no rhythmic bass.

## Chords and pads

- Clusters: three or more adjacent notes (E, F, F#: 52 53 54) or tritone stack (E, Bb: 52 58).
- Long notes (16 steps or more) with slow attack; filter closed; lots of reverb.
- Use [Drift](../../devices/modulators/Drift/AGENTS.md) and [Swell](../../devices/modulators/Swell/AGENTS.md) for slow pitch and filter movement.

## Melody and lead

- Very sparse: one note per 4 bars, for example the b2 (F5 = 77) or minor seventh, gate 2 and longer.
- Metallic or vocal sound; echo with long feedback.
- Mutations: [Wanderer](../../devices/sequencers/Wanderer/AGENTS.md) with `phrygian`, `density` 0.15, `reps` 8, `jump` 0.3.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 16 | drone only |
| Layer 2 | 16 | cluster pad, noise |
| Middle | 32 | hits, metal texture, filter opens |
| Peak | 16 | more dissonance, all layers |
| Wind-down | 32 | layers removed one by one |

Total 112 bars; at 56 BPM approximately 8 minutes.

## Dynamics and nuance

- Recognizable: low frequencies, dissonances that don't resolve, long silences, slow filter work.
- Common mistakes: too much movement; resolved chords (becomes film score); velocity too high; reverb too short; too many high frequencies.
- Keep it low in the mix; mono below 120 Hz.

## Matching devices, tunes and presets

- Synths: [Drone Synth](../../devices/synths/DroneSynth/AGENTS.md) (folder `Dark Ambient`), [Dissonant Cluster](../../devices/synths/DissonantCluster/AGENTS.md) (folders `Dark Ambient`, `Drone`), [Celestial Mechanics](../../devices/synths/CelestialMechanics/AGENTS.md) (folders `Dark Ambient`, `Horror`), [Paradox](../../devices/synths/Paradox/AGENTS.md) (folder `Dark Ambient`), [Mist](../../devices/synths/Mist/AGENTS.md) (folder `Dark Ambient`), [Layered Landscape](../../devices/synths/LayeredLandscape/AGENTS.md) (folder `Dark Ambient`), [Foundry](../../devices/synths/Foundry/AGENTS.md) (folder `Dark Ambient`), [Biotope](../../devices/synths/Biotope/AGENTS.md) (folder `Dark Ambient`), [Grain Cloud](../../devices/synths/GrainCloud/AGENTS.md) (folder `Dark Ambient`), [Formant Singer](../../devices/synths/FormantSinger/AGENTS.md) for a metallic or vocal lead.
- Tunes: for example [dissonant-cluster-styles](../../tunes/dissonant-cluster-styles.patchkamer-tunes.json), [drone-synth-styles](../../tunes/drone-synth-styles.patchkamer-tunes.json), [paradox-styles](../../tunes/paradox-styles.patchkamer-tunes.json), [formant-singer-styles](../../tunes/formant-singer-styles.patchkamer-tunes.json).
- Sequencers: [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Ambient & Cinematic`, preset `Dark Drone Evolution`, [presets](../../presets/clip-arranger.patchkamer-presets.json)), [Pattern Playlist](../../devices/sequencers/PatternPlaylist/AGENTS.md) (folder `Ambient and Cinematic`), [Wanderer](../../devices/sequencers/Wanderer/AGENTS.md).
- Effects: [Room](../../devices/effects/Room/AGENTS.md), [Resonator](../../devices/effects/Resonator/AGENTS.md), [Frequency Shifter](../../devices/effects/FrequencyShifter/AGENTS.md).

## Minimal starting setup

1. Drone Synth (folder `Dark Ambient`), one note E1 (28) throughout the whole song, via Step Sequencer (`ln` 16, `len` 64 or more).
2. Dissonant Cluster on a second track with a cluster on 52 53 54, long notes.
3. Drift on the filter of both synths; Room with long hall.
4. Optional Euclidean Rhythms for irregular low hits.
5. Mixer, Master Chain, Speakers; BPM 56.

## Additional notes

- Leave at least half the bars free of new hits; silence is an instrument.
- Change one parameter per section (filter, pitch, number of layers), not several.
- Check that the clusters are really dissonant (second or tritone) and that no chord resolves as a plain triad.
