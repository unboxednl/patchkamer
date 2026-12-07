# Style guide: jazz and blues

*Nederlandse versie (brontekst, leidend bij verschil): [jazz-blues.md](jazz-blues.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Blues: twelve-bar cycle, shuffle rhythm, dominant seventh chords, blue notes.
- Jazz: swing, walking bass, extended chords (7th, 9th, 13th), ii-V-I.
- Improvising melody on chord tones; the chord chart determines everything.

## Tempo and time signature

- 4/4 (sometimes 3/4 or 6/8). Blues shuffle 70 to 130 BPM, jazz 90 to 200 BPM; ballad 60 to 80.
- Swing: 0.3 to 0.5 (triplet swing 0.33; hard shuffle 0.5).

## Key and harmony

- Blues scale (C: 60 63 65 66 67 70) or mixolydian for dominant chords; jazz: dorian, mixolydian, lydian.
- Twelve-bar blues in C (C3 = 48): C7 = 48 52 55 58, F7 = 53 57 60 63, G7 = 55 59 62 65. Chart (each digit = 1 bar): I I I I | IV IV I I | V IV I V.
- Jazz `ii7 V7 Imaj7` in C: Dm7 G7 Cmaj7 (50 53 57 60 / 55 59 62 65 / 48 52 55 59). Minor: `iiø7 V7 i7` (Bm7b5 E7 Am7).
- Blues turnaround in bar 12: V (G7) or V IV.

## Rhythm

Shuffle (swing 0.33 on the sixteenths, felt as eighth-note triplets):

```
kick       X.......x.......     (step 0 and 8; vel 0.8 / 0.6)
snare      ....x.......x...     (step 4 and 12; vel 0.65)
ride/hat   x...x.x.x...x.x.     (jazz ride; vel 0.6 / 0.45; quarters with a swinging fill)
```

- Walking bass (quarter notes, 4 per bar): note on step 0, 4, 8, 12 (`x...x...x...x...`), note range 28 to 50; chord tones on beat 1 and 3, passing note on 2 and 4. Example C7: 36 40 43 41 (C E G F), gate 0.9.
- Shuffle bass (blues): `x.x.x.x.x.x.x.x.` on root note and fifth (C2 = 36 / G2 = 43), gate 0.7.
- Piano comping: short chords in unexpected places (step 3, 7, 10), vel 0.5 to 0.75.
- Microtiming: swing 0.33; snare slightly behind the grid; humanize `humT` 0.1, `humV` 0.2.
- Fill: short drum fill in bar 12 of the cycle.

## Bass

- Jazz: walking bass; blues: shuffle or boogie (`x.x.x.x.` with root note, third and fifth, sixth and minor seventh).
- Velocity 0.6 to 0.85 with small accents on beat 2 and 4.
- Gate long (0.8 to 1) for legato.

## Chords and pads

- Piano or organ: voicings with 7th and 9th, inversions to stay close together (see [MUSIC-THEORY](../MUSIC-THEORY_EN.md#3-chords-inversions-and-voicings)).
- Comping: question and answer with the melody; leave room.
- Blues organ can play long notes with light tremolo.

## Melody and lead

- Blues: blues scale, motifs with the blue note (F# in C: 66), 12 bars, call and response in the first 4 bars.
- Jazz: arpeggio of the chord in eighths (swing), emphasis on the 3rd and 7th; chromatic passing notes.
- Density 40 to 70 percent; phrases of 2 to 4 bars; final note on a chord tone.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 4 | piano or organ |
| Theme (12-bar cycle) | 12 | melody, bass, drums |
| Solo 1 | 12 | melody improvises |
| Solo 2 | 12 | another voice or extra activity |
| Theme | 12 | melody back |
| Outro | 4 | turnaround and last chord |

Total 56 bars; at 100 BPM approximately 2 minutes 14. For AABA form: A 8, A 8, B 8, A 8.

## Dynamics and nuance

- Recognizable: swing, walking bass, 7th chords, blue notes, a turnaround in bar 12.
- Common mistakes: straight sixteenths (no swing); triads instead of 7th chords; bass that doesn't move along the chord tones; melody outside the chord scale; a chart of 8 or 16 bars instead of 12 for blues.
- Velocity variation large and natural (0.45 to 0.9).

## Matching devices, tunes and presets

- Keys: [Stage Keys](../../devices/synths/StageKeys/AGENTS.md) (folder `Jazz`), [Four-Operator FM](../../devices/synths/FourOperatorFM/AGENTS.md) (folder `Jazz & Soul`), [Karplus String](../../devices/synths/KarplusString/AGENTS.md) (folder `Jazz`), [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (folder `Soul`).
- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) (folder `Jazz`, tunes `Swing` and `Brushes`), [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (folder `Jazz`), [Latin Percussion](../../devices/drums/LatinPercussion/AGENTS.md) (bossa nova).
- Bass: [Basic Mono](../../devices/synths/BasicMono/AGENTS.md), [Low Bass](../../devices/synths/LowBass/AGENTS.md).
- Sequencers: [Pattern Tracker](../../devices/sequencers/PatternTracker/AGENTS.md) (folder `Songwriting Forms`, presets `Twelve-Bar Blues` and `Jazz AABA Standard` in [pattern-tracker](../../presets/pattern-tracker.patchkamer-presets.json)), [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Jazz & Blues`, presets `Twelve-Bar Blues Shuffle` and `Jazz Blues in F`), [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) (folder `Funk and Jazz`).
- Effects: [Room](../../devices/effects/Room/AGENTS.md), [Tremolo](../../devices/effects/Tremolo/AGENTS.md).

## Minimal starting setup

1. Pattern Tracker or Clip Arranger with the 12-bar setup (track 1 drums, 2 bass, 3 piano, 4 melody).
2. Drum Kit (folder `Jazz`), BPM 100, swing 0.33.
3. Bass: walking bass as a Step Sequencer pattern, `len` 64 (4 bars) or via the tracker; to Basic Mono.
4. Piano via Stage Keys (folder `Jazz`), melody via a second Stage Keys or Karplus String.
5. Room (short); Mixer, Master Chain, Speakers.
