# Style guide: chiptune

*Nederlandse versie (brontekst, leidend bij verschil): [chiptune.md](chiptune.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- The sound of simple chips: square wave, pulse, triangle and noise; few voices at once.
- Fast arpeggios instead of chords; short, tight notes; dry and clear.
- Melodically and rhythmically simple, often in major or pentatonic, in small loops.

## Tempo and time signature

- 4/4. Range 100 to 180 BPM; typically 120 to 150.
- Swing: 0 (strictly straight).

## Key and harmony

- Major, minor or pentatonic; simple cadences.
- Example A minor (A3 = 57): Am = 57 60 64, F = 53 57 60, C = 48 52 55, G = 55 59 62; `i VI III VII` with each chord 1 bar (4-bar cycle).
- Alternative C major: `I V vi IV` (C G Am F).
- Chords are played as fast arpeggios (see below), not blocks.

## Rhythm

```
kick        X...x...X...x...     (steps 0, 4, 8, 12; vel 1.0 / 0.8; short pulsing kick)
snare/noise ....X.......X...     (steps 4, 12; short noise burst; vel 0.9)
hat/noise   x.x.x.x.x.x.x.x.     (eighth notes; vel 0.45; very short gate 0.15)
```

- Arpeggio (1/16): `xxxxxxxxxxxxxxxx`, three notes up and back (Am: 57 60 64 60), gate 0.5, vel 0.7. In [Pattern Tracker](../../devices/sequencers/PatternTracker/AGENTS.md) this can be done with the `ARP` effect: `value` 0x37 = minor chord, 0x47 = major.
- Bass figure (A1 = 33): triangle bass `x.x.x.x.x.x.x.x.` alternating octave (33, 45), gate 0.5; or quarter notes.
- Drum pattern with a 1/16 snare roll in the last bar of every 4.
- Microtiming: none; velocity pattern 0.8 / 0.5 / 0.65 / 0.5 for life.

## Bass

- Triangle or square wave; note range 28 to 52; short notes (gate 0.4 to 0.6), octave jumps.
- One voice; follows the chord root notes.
- No sub below 30 Hz; the chip bass is high and clear.

## Chords and pads

- No pads; chords are arpeggios in 1/16 (two to three notes per chord).
- Second arpeggio with 25% or 50% pulse wave in a higher register for color.
- Tremolo or vibrato (small pitch movement) on long notes.

## Melody and lead

- Square-wave lead; melody of 8 to 16 notes from major (C: 72 74 76 77 79 81 83 84) or pentatonic.
- Short notes (gate 0.5 to 0.7), 1/16 and 1/8; high speed.
- Repeat the motif 2 times; transpose up a step on the repeat; end on the root note.
- Density 60 to 90 percent.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 4 | arpeggio only |
| Theme A | 8 | melody, bass, drums |
| Theme A' | 8 | second arpeggio added |
| Theme B | 8 | different chords, melody higher |
| Theme A | 8 | all layers |
| Outro | 4 | winding down |

Total 40 bars; at 140 BPM approximately 1 minute 8. Chiptune loops often repeat; extend through repetition.

## Dynamics and nuance

- Recognizable: fast arpeggios, square wave, short noise drums, no reverb, hard velocity switches.
- Common mistakes: reverb or chorus; too many voices at once (the chip has 3 to 5); long gates; chord blocks instead of arpeggios.
- Velocity often fixed (0.7 or 1); small accents.

## Matching devices, tunes and presets

- Synths: [Basic Mono](../../devices/synths/BasicMono/AGENTS.md) (folder `Chiptune`, `Square Lead`, `Triangle Bass`), [Duofone](../../devices/synths/Duofone/AGENTS.md) (folder `Chiptune`), [Cross Mod Mono](../../devices/synths/CrossModMono/AGENTS.md) (folder `Chiptune`), [Patchbay Synth](../../devices/synths/PatchbaySynth/AGENTS.md) (folder `Chiptune`), [Four-Operator FM](../../devices/synths/FourOperatorFM/AGENTS.md) (folder `Chiptune`), [Samplebank](../../devices/samplers/Samplebank/AGENTS.md) (folder `Chiptune`).
- Sequencers: [Pattern Tracker](../../devices/sequencers/PatternTracker/AGENTS.md) (folder `Module Classics`, presets `Chiptune Hero Loop` and `Chip Boss Battle` in [pattern-tracker](../../presets/pattern-tracker.patchkamer-presets.json)), [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Retro & Game`, preset `Chiptune Adventure`), [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) (rate 1, gate 0.5).
- Drums: [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) or [Click Synth](../../devices/drums/ClickSynth/AGENTS.md); small and dry.
- Tunes: [basic-mono-styles](../../tunes/basic-mono-styles.patchkamer-tunes.json), [samplebank-styles](../../tunes/samplebank-styles.patchkamer-tunes.json).

## Minimal starting setup

1. Pattern Tracker (`rowsPerBeat` 4) with four tracks: lead, arpeggio, bass, drums; BPM 140, swing 0.
2. Track 1 to Basic Mono (square wave), track 2 to Duofone (pulse), track 3 to Basic Mono (triangle), track 4 to Drum Machine.
3. No effects, or very light.
4. Mixer, Master Chain, Speakers.

## Additional notes

- Keep the number of simultaneous voices low (four or five tracks) and give each voice its own register.
- Use short patterns (`len` 16 or 32) and repeat them; change comes from chord changes and transposition.
- Check that the gates stay short (0.15 to 0.6) and that there's no reverb in the chain.
