# Style guide: lo-fi

*Nederlandse versie (brontekst, leidend bij verschil): [lo-fi.md](lo-fi.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Warm, dusty, calm. Jazz chords (m7, maj7, 9), soft drums with swing, light noise and pitch wobble.
- Short loops of 2 or 4 bars; the emphasis is on mood, not virtuosity.
- Imperfection is the goal: small timing and velocity differences.

## Tempo and time signature

- 4/4. Range 70 to 90 BPM; typically 75 to 85.
- Swing: 0.15 to 0.3; high enough to feel, low enough not to become shuffle.

## Key and harmony

- Major or minor with jazz extensions (7th, 9th).
- Example C major (C3 = 48): `ii7 V7 Imaj7 vi7` = Dm7 G7 Cmaj7 Am7 (50 53 57 60 / 55 59 62 65 / 48 52 55 59 / 57 60 64 67).
- Alternative D minor: `i7 iv7 VII7 IIImaj7` (Dm7 Gm7 C7 Fmaj7).
- Chord change every bar or every two bars; cycle of 4 or 8 bars.

## Rhythm

```
kick       X.......X.x.....     (step 0, 8, 10; vel 0.9 / 0.7)
snare      ....x.......x...     (step 4, 12; vel 0.7; soft)
hat closed o.o.o.o.o.o.o.o.     (eighth notes; vel 0.4)
ghost hat  .g.g.g.g.g.g.g.g     (vel 0.2 to 0.3; with swing)
```

- Swing 0.2; kick and snare slightly delayed (`mt` 0.03 to 0.08 step) for a laid-back feel.
- Bass figure (C2 = 36): `x.....x...x.....` (step 0, 6, 10), notes 36 43 38, gate 0.7.
- Variation: every 4 bars leave out a hat; every 8 bars a small fill (rimshot on step 14).
- Humanize: `humV` 0.15 and `humT` 0.15 on the drums.

## Bass

- Round, warm, low filter; note number 28 to 45; gate 0.6 to 1.
- Follows the chord root notes with the occasional passing note (fifth or leading note).
- Velocity 0.6 to 0.8; no strong accents.

## Chords and pads

- Electric piano, guitar or organ sound with 7th and 9th chords, played in inversions (voice leading).
- Chord on step 0 and 6, gate 0.5 to 0.9, vel 0.4 to 0.65 with varying velocity per note.
- Chorus and tape wobble; low filter cutoff.

## Melody and lead

- Simple, sparse: motif of 3 to 6 notes from major pentatonic (C: 72 74 76 79 81) or dorian.
- Density 20 to 40 percent; lots of rests, long notes (gate 1).
- Variation by changing one note per repeat.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 4 | chords and noise |
| Loop A | 8 | drums, bass, chords |
| Loop B | 8 | melody added |
| Break | 4 | drums gone, chords |
| Loop A' | 8 | all layers, small variation |
| Outro | 4 | fading out |

Total 36 bars; at 80 BPM approximately 1 minute 48. Lo-fi loops are often repeated; extend by repeating the loops.

## Dynamics and nuance

- Recognizable: soft velocity, swing, jazz chords, light noise, low filter.
- Common mistakes: too hard a kick; tight hats without swing; too-simple chords (triads only); too many layers; no delay on the snare.

## Matching devices, tunes and presets

- Chords: [Stage Keys](../../devices/synths/StageKeys/AGENTS.md) (folder `Lo-fi`), [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (folder `Lo-fi`), [Poly Chorus](../../devices/synths/PolyChorus/AGENTS.md) (folder `Lo-fi`), [Triple Osc Poly](../../devices/synths/TripleOscPoly/AGENTS.md) (folder `Lo-fi`), [Bowed Ensemble](../../devices/synths/BowedEnsemble/AGENTS.md) (folder `Lo-fi`), [Karplus String](../../devices/synths/KarplusString/AGENTS.md) (folder `Lo-fi`), [Four-Operator FM](../../devices/synths/FourOperatorFM/AGENTS.md) (folder `Hip-hop & Lo-fi`).
- Pads and textures: [Mist](../../devices/synths/Mist/AGENTS.md) (folder `Lo-fi`), [Layered Landscape](../../devices/synths/LayeredLandscape/AGENTS.md) (folder `Lo-fi`), [Biotope](../../devices/synths/Biotope/AGENTS.md) (folder `Lo-fi`).
- Drums: [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md) (folder `Hip-hop`, tune `Dusty Lo-fi`), [Samplebank](../../devices/samplers/Samplebank/AGENTS.md) (folder `Lo-fi`), [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) (folder `Hip-hop`).
- Sequencers: [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md) (folder `Lo-fi` in [chord-sequencer](../../presets/chord-sequencer.patchkamer-presets.json)), [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Hip-Hop & Chill`, preset `Lo-fi Late Night`), [Pattern Playlist](../../devices/sequencers/PatternPlaylist/AGENTS.md) (folder `Hip-hop and Soul`, preset `Lo-fi Rainy Window`).
- Effects: [Chorus](../../devices/effects/Chorus/AGENTS.md), [Grit](../../devices/effects/Grit/AGENTS.md), [Tremolo](../../devices/effects/Tremolo/AGENTS.md), [Room](../../devices/effects/Room/AGENTS.md), [Filter](../../devices/effects/Filter/AGENTS.md).

## Minimal starting setup

1. Loop Slicer or Drum Kit (soft, hip-hop folder); BPM 80, swing 0.2.
2. Chord Sequencer track A `minor7` (root 50) to Stage Keys; track B bass `single` (root 38) to Basic Mono.
3. Step Sequencer for a small melody.
4. Chorus, Grit (light) and Room on the chords; Filter closed (high frequencies cut).
5. Mixer, Master Chain, Speakers; keep it quiet (velocity ≤ 0.7).

## Additional notes

- Keep the loops short (4 or 8 bars) and let the human imperfections come from velocity and `mt`.
- Keep all velocities under 0.85; no note at exactly 1.0 except possibly the kick.
- Check that the chords have a seventh or ninth and that the swing is on the hats.
