# Style guide: ballad

*Nederlandse versie (brontekst, leidend bij verschil): [ballad.md](ballad.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Slow, expressive, melody-first. Soft start, gradual build-up toward an emotional chorus.
- Piano or guitar, strings, soft drums or no drums at the start.
- Lots of breathing room; every phrase gets time.

## Tempo and time signature

- 4/4 (sometimes 6/8 or 12/8). Range 55 to 85 BPM; typically 62 to 72.
- Swing: 0, or 0.2 for a soft 6/8 feel.

## Key and harmony

- Major or minor with flowing, singable chords; inversions for a smooth bass.
- Example C major (C3 = 48): `I V vi IV` (C G Am F), or `I vi IV V` (C Am F G: 48 52 55 / 57 60 64 / 53 57 60 / 55 59 62).
- Minor: `i VI III VII` (Am F C G) or `i iv V i` with G# (Am Dm E Am: 57 60 64 / 50 53 57 / 52 56 59 / 57 60 64).
- Chord change per bar or per two bars; a V → I or IV → I cadence at the end.

## Rhythm

Soft accompaniment, eighth-note basis:

```
kick       X.......x.......     (steps 0 and 8; vel 0.7 / 0.5)
rim/snare  ........x.......     (step 8; soft, vel 0.5)
hat closed o.o.o.o.o.o.o.o.     (eighth notes; vel 0.35)
```

- Piano arpeggio in eighths: `xoxoxoxoxoxoxoxo` over 16 steps (1/8 notes on steps 0, 2, 4, ... ) or long chords `x...............`.
- Bass figure: root note on step 0 and fifth on step 8 (`x.......x.......`), gate 0.9, vel 0.6.
- Microtiming: no swing; humanize the piano lightly with `humT` 0.1 and `humV` 0.15.
- Soft drums only from the second verse or chorus onward; gone again in the bridge.

## Bass

- Round and warm; note range 28 to 48; long notes (gate 0.8 to 1).
- Follows root notes; inversion basses (E under C: 40) for a gliding line.
- Velocity 0.5 to 0.7.

## Chords and pads

- Piano arpeggio or chord structure in long notes (gate 1), vel 0.45 to 0.7.
- Strings as a pad from the chorus onward (vel 0.5 to 0.7) with crescendo.
- Guitar-like pluck with Karplus String; light chorus.

## Melody and lead

- Singable melody with long notes (gate 1 to 2) and a high point at the end of the phrase.
- Example C major (C5 = 72): 72 76 79 77 76 72 74 72, ending on the root note.
- Density 40 to 60 percent; question and answer over two bars.
- Chorus an octave higher (+12) or with a jump to the fifth.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 4 | piano |
| Verse 1 | 16 | piano, bass, melody |
| Chorus | 16 | strings, soft drums |
| Verse 2 | 16 | soft hats added |
| Chorus | 16 | all layers |
| Bridge | 8 | only piano and melody, then crescendo |
| Chorus (last) | 16 | melody +12, strings full |
| Outro | 4 | piano, last chord tailing off |

Total 96 bars; at 66 BPM approximately 5 minutes 49.

## Dynamics and nuance

- Recognizable: long crescendos, rests that suggest breathing, a melody that rises.
- Common mistakes: too fast; too many drums too early; chords too dense and too low; no rest before the chorus; constant velocity.
- Wide velocity range: verse 0.4 to 0.6, chorus 0.7 to 1.

## Matching devices, tunes and presets

- Keys and string: [Stage Keys](../../devices/synths/StageKeys/AGENTS.md) (folder `Ballad`), [Karplus String](../../devices/synths/KarplusString/AGENTS.md) (folder `Ballad`), [Bowed Ensemble](../../devices/synths/BowedEnsemble/AGENTS.md) (folder `Ballad`), [Four-Operator FM](../../devices/synths/FourOperatorFM/AGENTS.md) (folder `Pop`).
- Pads: [Mist](../../devices/synths/Mist/AGENTS.md), [Layered Landscape](../../devices/synths/LayeredLandscape/AGENTS.md).
- Drums (soft): [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) (folder `Pop`, tune `Backbeat`; keep velocity low).
- Sequencers: [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md) (folder `Ballad` in [chord-sequencer](../../presets/chord-sequencer.patchkamer-presets.json)), [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) (folder `Ambient and Cinematic`, for slow arpeggios), [Wanderer](../../devices/sequencers/Wanderer/AGENTS.md) (folder `Ambient and Slow`, preset `Slow Song`).
- Effects: [Room](../../devices/effects/Room/AGENTS.md), [Chorus](../../devices/effects/Chorus/AGENTS.md).

## Minimal starting setup

1. Chord Sequencer (track A piano, `major` or `minor`, `division: 8`, root 48) to Stage Keys.
2. Step Sequencer or Wanderer for the melody, to Karplus String or Stage Keys.
3. Chord Sequencer track B for strings (`fifth`, `division: 8`) to Bowed Ensemble.
4. Soft Drum Kit; Room with a medium-length hall.
5. Mixer, Master Chain, Speakers; BPM 66, swing 0.
