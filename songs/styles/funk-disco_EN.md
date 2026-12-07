# Style guide: funk and disco

*Nederlandse versie (brontekst, leidend bij verschil): [funk-disco.md](funk-disco.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Groove above all. Funk: syncopated bass, short chord stabs, ghost notes. Disco: four on the floor, octave bass, strings and open hi-hat.
- Tight band feel; each voice has its own rhythmic gap.
- Seventh chords and dorian/mixolydian colors.

## Tempo and time signature

- 4/4. Funk 95 to 115 BPM, disco 110 to 126 BPM.
- Swing: funk 0.1 to 0.25 (sixteenth notes), disco 0 to 0.1.

## Key and harmony

- Dorian, mixolydian, blues; one or two chords with sevenths.
- Example E minor/dorian (E2 = 40): Em7 = 52 55 59 62, A7 = 45 49 52 55 (or 57 61 64 67), Dm7 = 50 53 57 60.
- Funk: `i7 IV7` (Em7 A7) or a one-chord jam on Em7 (vamp), 2 bars per chord.
- Disco: `i7 iv7 VII7 III` (Am7 Dm7 G7 Cmaj7: 57 60 64 67 / 50 53 57 60 / 55 59 62 65 / 48 52 55 59).

## Rhythm

Funk (16 steps, ghost-rich snare):

```
kick       X..x..x...x.....     (steps 0, 3, 6, 10; vel 1.0 / 0.8)
snare      ....X..g.g..X..g     (steps 4, 12 accent; ghosts steps 7, 9, 15; vel 0.3)
hat closed xoxoxoxoxoxoxoxo     (sixteenth notes; x 0.7 / o 0.45)
```

Disco (four on the floor with open hat):

```
kick       X...X...X...X...
clap       ....X.......X...
hat open   ..X...X...X...X.     (offbeat; vel 0.8)
hat closed xoxoxoxoxoxoxoxo
```

- Funk bass (E1 = 28): `x..x..x...x.x...` notes 40 40 43 40 45 (E2 = 40), ghost notes on steps 9, 11 (vel 0.3), gate 0.3 to 0.5.
- Disco bass: octave pulse `x.x.x.x.x.x.x.x.` alternating 40 and 52 (E2 / E3), gate 0.5.
- Microtiming: swing 0.15 on funk sixteenth notes; hats slightly behind the grid.
- Fill: tom loop at 1/16 in the last 4 steps of every 4 or 8 bars.

## Bass

- Funk: 16 steps, short notes, lots of ghost notes (vel 0.25 to 0.4), accent on 1 (vel 1.0), occasional slides.
- Disco: continuous eighth or sixteenth notes, octave jumps (E2 / E3), gate 0.4 to 0.6, vel 0.8.
- Keep the bass tight with the kick; leave space on steps 1 and 2 in funk.

## Chords and pads

- Funk: short stabs (gate 0.2 to 0.35) on steps 3, 6, 10, 13 (`...x..x...x..x..`), chord Em7 (52 55 59 62), vel 0.6 to 0.85.
- Disco: strings in long notes (gate 1, vel 0.5), plus syncopated piano or guitar stabs (steps 2, 6, 10, 14).
- Electric piano or organ in funk; strings and horns in disco.

## Melody and lead

- Funk: short riffs of 4 to 6 notes from minor pentatonic (E: 64 67 69 71 74), in call and response with the bass.
- Disco: singable line with long notes and octave jumps; strings run upward (E dorian) for build-up.
- Density 40 to 60 percent.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 8 | drums, bass |
| Verse | 16 | chord stabs, bass, drums |
| Chorus | 8 | strings/horns added, melody |
| Verse 2 | 16 | like the verse |
| Bridge / break | 8 | drums and bass only, or bass solo |
| Chorus | 8 | all layers |
| Outro | 8 | wind down |

Total 72 bars; at 112 BPM approximately 2 minutes 34.

## Dynamics and nuance

- Recognizable: ghost notes, short stabs, a gap on beat 1 of some bars, accent on 1.
- Common mistakes: all notes the same length; no ghost notes; bass hitting on every sixteenth; chords too long; swing on the kick.
- Variation of velocity: 0.25 (ghost) to 1.0 (accent).

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (folder `Funk & disco`, tunes `Funk` and `Disco`), [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md) (folder `Funk`), [Samplebank](../../devices/samplers/Samplebank/AGENTS.md) (folder `Funk & Disco`).
- Bass: [Basic Mono](../../devices/synths/BasicMono/AGENTS.md) (folder `Funk`), [Low Bass](../../devices/synths/LowBass/AGENTS.md) (folder `Funk`), [Duofone](../../devices/synths/Duofone/AGENTS.md) (folder `Funk & Disco`), [Cross Mod Mono](../../devices/synths/CrossModMono/AGENTS.md) (folder `Funk & Disco`), [Patch Mono](../../devices/synths/PatchMono/AGENTS.md) (folder `Funk & Disco`).
- Keys and strings: [Stage Keys](../../devices/synths/StageKeys/AGENTS.md) (folders `Funk`, `Disco`), [Triple Osc Poly](../../devices/synths/TripleOscPoly/AGENTS.md) (folders `Funk`, `Disco`), [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (folder `Disco & Funk`), [Bowed Ensemble](../../devices/synths/BowedEnsemble/AGENTS.md) (folder `Disco & Funk`), [Poly Chorus](../../devices/synths/PolyChorus/AGENTS.md) (folder `Funk & Disco`).
- Sequencers: [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md) (folder `Funk & Disco` in [chord-sequencer](../../presets/chord-sequencer.patchkamer-presets.json)), [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Funk, Soul & Disco`), [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) (folders `House and Disco`, `Funk and Jazz`), [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md) (folder `Bass Lines`).
- Effects: [Chorus](../../devices/effects/Chorus/AGENTS.md), [Phaser](../../devices/effects/Phaser/AGENTS.md), [Room](../../devices/effects/Room/AGENTS.md).

## Minimal starting setup

1. Drum Kit (folder `Funk & disco`), BPM 112, swing 0.15 (funk) or 0 (disco).
2. Step Sequencer: funk bass (note 40, ghosts) to Basic Mono or Low Bass.
3. Chord Sequencer: track A `minor7` (root 52), `division: 1`, stab pattern, to Stage Keys.
4. Optional strings via a second Chord Sequencer track to Bowed Ensemble.
5. Chorus or Phaser on the keys; Mixer, Master Chain, Speakers.

## Example song: Sunday Pocket

[sunday-pocket](../funk/sunday-pocket.patchkamer-song.json) (104 BPM, swing 0.12, E dorian, 104 bars: intro, verse, pre, hook, verse, break, organ solo, final hook, outro) is a funk song with naturalistic sound sources and demonstrates:

- **[Acoustic Drums](../../devices/drums/AcousticDrums/AGENTS.md)** (tune `Funk Ghost Heavy`, folder `Funk`) as the `drums` track of a Clip Arranger. The track follows the device's sound list (`noteNames`) and sends notes, not `trig`. A ghost snare is note 38 with velocity below the tune's `ghost` threshold (0.45; in the song 0.25 to 0.4), a regular snare 0.8 to 0.9 (below the rimshot threshold 0.95), a rimshot is note 40, side stick 37, pedal hat 44, open hat 46 (the next closed hat 42 cuts it off), ride 51 and bell 53, crash 49, toms 41, 43, 45, 47, 48 and 50. Fills are tom loops, a snare build-up that rises from ghost to full hit (the ghost threshold is crossed naturally) and a rimshot hit on the final bar.
- **The kit is not part of the song.** The tune only stores settings (Mid mic, 31 MB, 75 files): whoever opens the song clicks "Load kit" on Acoustic Drums, otherwise the song plays without drums. So measure such a song with a loaded kit (`check-song.py` measures without the kit and then only gives the other channels).
- **[Drawbar Organ](../../devices/synths/DrawbarOrgan/AGENTS.md)** (tune `Pocket Swirl`, folder `Funk`): soft offbeat stabs on the eighth notes in the verses, held chords in the hook, a bluesy solo (E minor pentatonic with the blue note Bb, dorian sixth and dominant-ninth colors above A and D) in the organ solo. The rotary speaker is controlled from the clips with a CC lane `rotary` (`hold`; 0.1 stop in the break, 0.5 slow, 0.9 fast): slow in the verses, fast from the middle of the solo and in the hooks.
- **Chords and bass:** Em9 and A9 in the verses (eight bars `Em9 Em9 A9 A9 Em9 Em9 D9 A9`), `Gmaj7 A9 Gmaj7 A9 Bm7 A9 D9 Em9` in the hook. The only notes outside E dorian are the C (the seventh of D9, a bluesy borrow from mixolydian) and the blue note Bb in the organ solo; counted on paper across all tracks. The bass ([Guitar](../../devices/synths/Guitar/AGENTS.md), tune `Funky Pocket Bass`) plays a pattern per bar with short notes, ghost notes (velocity 0.22 to 0.3) and octave jumps, and a single hit in the stop of the pre. Guitar (`Funk Chicken`), pluck keys (Stage Keys, `Funk Comb`) and organ each have their own rhythmic gap; the brass stabs ([Brass Section](../../devices/synths/BrassSection/AGENTS.md), `Funk Horns`) are in the hook and on the turnaround.
- **Mix:** six Mixer channels, a short room on the drums (send) and a plate reverb on pluck keys, organ and brass (group), Master Chain with the preset `Funk / disco` and ceiling -3 dBTP; the break sits about 5 dB below the hook.
