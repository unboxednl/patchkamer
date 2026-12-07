# Style guide: neo-classical

*Nederlandse versie (brontekst, leidend bij verschil): [neo-classical.md](neo-classical.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Piano-driven, intimate modern classical music with strings and a lot of nuance.
- Simple, repeating figures (arpeggios, ostinatos) over which a melody floats.
- Rubato feel, wide dynamics, lots of space; no drums or very subtle percussion.

## Tempo and time signature

- 4/4, 3/4 or 6/8. Range 50 to 100 BPM; typically 60 to 80.
- Swing: 0. For a human feel: `humT` 0.15, `humV` 0.2.

## Key and harmony

- Major or minor, sometimes dorian/lydian; colorful 7th and add9 chords.
- Example A minor (A3 = 57): `i VI III VII` (Am F C G), or `i iv VI V` (Am Dm F E: 57 60 64 / 50 53 57 / 53 57 60 / 52 56 59).
- C major (C3 = 48): `I iii vi IV` = C Em Am F (48 52 55 / 52 55 59 / 57 60 64 / 53 57 60).
- Smooth bass via inversions (stepwise); each chord 1 or 2 bars.

## Rhythm

3/4 arpeggio (12 steps) or 4/4 (16 steps); piano arpeggio:

```
arp 4/4    xoxoxoxoxoxoxoxo     (eighths with soft inner voice; x 0.6 / o 0.4)
arp 3/4    xoxoxoxoxoxo         (12 steps; pattern length 12)
bass       X.......x.......     (steps 0 and 8; vel 0.7 / 0.5)
```

- Arpeggios move up and down by the eighth note (Am: 57 60 64 69 64 60).
- Bass figure: long note on the first beat, fifth on beat 3.
- Percussion (optional): soft timpani on beat 1 in the build-up, `X...............` (vel 0.6).
- Microtiming: light rubato via `mt` ±0.1 and velocity variation; ritardando by placing the last notes of a phrase 0.05 step late.

## Bass

- Warm cello-like or piano low register; note range 33 to 52.
- Long notes (gate 1 or longer), legato; octave doubling (A1 and A2: 33 and 45).
- Velocity 0.5 to 0.75; accent on beat 1.

## Chords and pads

- Piano chords in long notes or arpeggios, vel 0.4 to 0.7.
- Strings (violin, cello) in long notes and tremolo, vel 0.3 to 0.6 with crescendo toward the high point.
- Pedal (sustain): let chords ring longer than the next note (gate 1.2 to 1.5).

## Melody and lead

- Singable melody of 2 to 4 bars; motif of 3 to 5 notes, repeated and varied (sequence: the same figure a step higher).
- Example A minor (A4 = 69): 69 72 71 69 67 64 | 65 67 69 (ending on the root note).
- Long notes (gate 1 to 2) alternate with short ones; density 40 to 60 percent.
- High point at the end of the second phrase, then rest.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 4 | piano arpeggio |
| Theme A | 8 | melody on piano |
| Theme A' | 8 | strings added |
| Development B | 8 | different chords, melody higher |
| High point | 8 | all layers, crescendo, melody +12 |
| Return A | 8 | like the beginning, soft |
| Outro | 4 | piano, fading out |

Total 48 bars; at 72 BPM approximately 2 minutes 40.

## Dynamics and nuance

- Recognizable: wide dynamics (0.25 to 1), long crescendos, expressive rests, no fixed drum beat.
- Common mistakes: constant velocity; too regular timing; too many instruments; chord change on every beat; melody in the same register as the accompaniment.
- Use pedal notes (long) and let the last note ring out.

## Matching devices, tunes and presets

- Piano and strings: [Stage Keys](../../devices/synths/StageKeys/AGENTS.md) (folder `Ballad`, soft tine piano), [Karplus String](../../devices/synths/KarplusString/AGENTS.md) (folders `Ballad`, `Folk`), [Bowed Ensemble](../../devices/synths/BowedEnsemble/AGENTS.md) (folders `Neo-classical`, `Film Score`), [Four-Operator FM](../../devices/synths/FourOperatorFM/AGENTS.md) (folder `Pop`, soft keys).
- Sequencers: [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md) (folder `Neo-classical` in [chord-sequencer](../../presets/chord-sequencer.patchkamer-presets.json)), [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Classical & Neo-Classical`, presets `Neo-Classical Piano Etude` and `Sonata Form Allegro`), [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) (folder `Ambient and Cinematic`, patterns such as `Slow Harp`), [Pattern Tracker](../../devices/sequencers/PatternTracker/AGENTS.md).
- Effects: [Room](../../devices/effects/Room/AGENTS.md) (soft hall), [Chorus](../../devices/effects/Chorus/AGENTS.md) light.
- Tunes: [stage-keys-styles](../../tunes/stage-keys-styles.patchkamer-tunes.json), [bowed-ensemble-styles](../../tunes/bowed-ensemble-styles.patchkamer-tunes.json), [karplus-string-styles](../../tunes/karplus-string-styles.patchkamer-tunes.json).

## Minimal starting setup

1. Scale Arpeggiator (`up`, `rate` 2) or Step Sequencer for the piano arpeggio, to Stage Keys.
2. Chord Sequencer for chords (track A `minor` or `major`, `division: 8`) to the same or a second Stage Keys.
3. Chord Sequencer track B for strings (long notes) to Bowed Ensemble.
4. Step Sequencer or Wanderer for the melody, to Karplus String or Stage Keys.
5. Room (soft); Mixer, Master Chain, Speakers; BPM 72, no drums.
