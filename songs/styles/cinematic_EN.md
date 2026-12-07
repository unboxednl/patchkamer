# Style guide: cinematic

*Nederlandse versie (brontekst, leidend bij verschil): [cinematic.md](cinematic.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Film-score-like: build-up of tension, big climaxes, strings, low horns, ostinati and impacts.
- Dynamics are the main tool: from almost silent to full and back.
- Harmony carries the story; rhythm is often an ostinato or a slow pulse.

## Tempo and time signature

- 4/4 (sometimes 3/4 or 6/8). Range 60 to 130 BPM; epic build-up 90 to 110, tension 60 to 80.
- Swing: 0.

## Key and harmony

- Minor for drama, major or lydian for hope. Lots of pedal tone (root note in the bass) with a moving upper voice.
- Example D minor (D3 = 50): `i VI III VII` = Dm Bb F C (50 53 57 / 46 50 53 / 53 57 60 / 48 52 55), each chord 2 bars.
- Cinematic minor `i bVI bVII` = Dm Bb C (50 53 57 / 46 50 53 / 48 52 55); major hope `I bVII IV` (D C G).
- Pedal bass: D1 = 26 or D2 = 38 sustains under changing chords.

## Rhythm

Ostinato (strings, 1/8) as the engine:

```
ostinato   x.x.x.x.x.x.x.x.     (eighth notes; vel 0.5, crescendo to 0.9 over 8 bars)
timpani    X.......X.......     (steps 0 and 8; vel 1.0 / 0.8; low tom)
impact     X...............     (one per section; vel 1.0)
```

- Slow pulse: one hit per beat or per bar; no swing.
- Percussion build-up: a snare roll at 1/16 → 1/32 with velocity 0.2 → 1.0 over 4 to 8 bars.
- Microtiming: not needed; create variation with velocity (`humV` 0.1).
- Silence as an effect: 1 to 2 beats of nothing before a climax.

## Bass

- Pedal bass or drone: note number 24 to 40, long notes (8 to 16 steps), vel 0.6 to 0.8.
- Low horns or cellos: 1/4 or 1/2 notes following the chord root notes.
- Impact: one deep hit (kick or low boom) on step 0 of a section.

## Chords and pads

- Strings: wide chord (Dm: 50 53 57 + 62), long notes (gate 1), vel 0.5 to 0.8 with crescendo.
- Choir or pad in a higher register (60 to 79); brass (cluster 38 45 50) for power.
- Voice leading: use inversions that keep a common tone.

## Melody and lead

- Theme of 4 to 8 notes, for example D minor (D4 = 62): 62 65 69 74 72 69 65 62; repeat, vary the last note.
- Long notes (gate 1.2) with a soft attack; solo instrument (cello or piano) against strings.
- Climax on the last repetition an octave higher (+12).

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 8 | drone or pad only |
| Theme | 16 | solo melody on pad, ostinato soft |
| Build-up | 16 | ostinato, brass, percussion; crescendo |
| Climax | 16 | all layers, theme +12, impact |
| Wind-down | 8 | layers removed, melody only |
| Epilogue | 8 | drone, last chord, fade |

Total 72 bars; at 90 BPM approximately 3 minutes 12.

## Dynamics and nuance

- Recognizable: big crescendos (0.3 → 1.0 over 8 to 16 bars), brass at the climax, silence before impact.
- Common mistakes: climax too early; no contrast; chord changes too fast; ostinato with constant velocity; too many instruments in the same register.
- Use Multi-Segment Envelope for filter and volume across the whole song.

## Matching devices, tunes and presets

- Strings and choir: [Bowed Ensemble](../../devices/synths/BowedEnsemble/AGENTS.md) (folders `Cinematic`, `Film Score`), [Poly Chorus](../../devices/synths/PolyChorus/AGENTS.md) (folder `Cinematic`), [Triple Osc Poly](../../devices/synths/TripleOscPoly/AGENTS.md) (folder `Cinematic`), [Supersaw Swarm](../../devices/synths/SupersawSwarm/AGENTS.md) (folder `Cinematic`), [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (folder `Cinematic`).
- Brass: [Brass Section](../../devices/synths/BrassSection/AGENTS.md) and [Brass Studio](../../devices/synths/BrassStudio/AGENTS.md) for low horns and brass.
- Textures and impacts: [Mist](../../devices/synths/Mist/AGENTS.md), [Celestial Mechanics](../../devices/synths/CelestialMechanics/AGENTS.md), [Foundry](../../devices/synths/Foundry/AGENTS.md) (folder `Cinematic`), [Paradox](../../devices/synths/Paradox/AGENTS.md) (folder `Cinematic`), [Drone Synth](../../devices/synths/DroneSynth/AGENTS.md) (folder `Cinematic`), [Samplebank](../../devices/samplers/Samplebank/AGENTS.md) (folder `Cinematic`), [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md) (folder `Cinematic`).
- Sequencers: [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md) (folders `Cinematic`, `Film Score` in [chord-sequencer](../../presets/chord-sequencer.patchkamer-presets.json)), [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Ambient & Cinematic`), [Pattern Playlist](../../devices/sequencers/PatternPlaylist/AGENTS.md) (preset `Film Score Tension Cue`), [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) (folder `Ambient and Cinematic`).
- Modulation and effects: [Multi-Segment Envelope](../../devices/modulators/Mseg/AGENTS.md), [Swell](../../devices/modulators/Swell/AGENTS.md), [Room](../../devices/effects/Room/AGENTS.md).

## Minimal starting setup

1. Chord Sequencer: track A (strings, `minor`, root 50, progression `[0,-4,3,-2]` works with `fifth`) to Bowed Ensemble; track B bass `single` root 38 to Drone Synth.
2. Step Sequencer: ostinato in eighth notes to Karplus String or Bowed Ensemble.
3. Drum Kit (or Samplebank) for timpani and impact, triggered by a Step Sequencer (note 36).
4. Mseg or Swell for crescendo; Room with long hall.
5. Mixer, Master Chain, Speakers; BPM 90.

## Additional notes

- Plan the climax at approximately two-thirds of the song and build towards it for at least 16 bars.
- Write crescendos explicitly as velocity sequences (0.3 to 1.0) or with a modulator; a crescendo doesn't happen by itself.
- Only place impacts on step 0 of a new section, never in the middle of a bar.
