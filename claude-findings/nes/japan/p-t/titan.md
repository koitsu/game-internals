# Titan (J)

Titan (Japan).nes

- MD5: 2005a7d3959be0f4c3a29506d652a23a
- SHA1: 6ba743d391a82fdf885c57e65331aa6173bdebd7
- SHA256: 310c7df6c5363b9c61ae28603d400ac2d327f4dc690319200a402acf6e49f149

## Secrets

### Sound test

1. Hold **A, B, Select, Start and Down** together on controller 1.
2. Switch the game on or press Reset, and keep holding until MUSIC SOUND TEST UTILITY appears.
3. **Select** changes the line (music, sound, effects), **Up** and **Down** change the number, **A** plays.
4. **Start** goes on to the title.

Confirmed: tried in the emulator.

### Skip a stage

1. Hold **A, B, Select, Start and Down** on controller 1 and also **A and B** on controller 2.
2. Switch the game on or press Reset. Keep holding for a moment.
3. Let go of controller 1, but keep holding **A and B** on controller 2.
4. On controller 1 press **A, A, A, B, B, B, A, A, A**, one after the other, and then any button once more. The game goes on to the title.
5. While you play, hold **A, B, Select, Start and Down** on controller 1. The stage is finished at once.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $F8E1, RESET $C000, IRQ $F951.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words.

Pad routine: the controllers are read at bank 7 $F883. Buttons in `$18`, `$19`, `$16`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secrets: buttons held at reset

The pad routine is $F876. It gives back both ways of reading controller 1 in X and controller 2 in Y.

After the reset (bank 7 $C5EC, before the title) the routine $C911 looks once at the buttons. Only if controller 1 is $F4 (A+B+Select+Start+Down):

- Controller 2 = 0: $C971, the sound test. Select changes the line `$40`, Up/Down the numbers `$41`-`$43`, A plays, Start leaves.
- Controller 2 = $C0 (A+B): loop $C92B. It compares each new press on controller 1 with the table $C967 `80 80 80 40 40 40 80 80 80 FF`; controller 1 must be free between two presses. The press after the ninth finds the $FF and sets `$E4` = 1 ($C959). If controller 2 changes or a press is wrong, the loop ends without it.

During a stage bank 0 $82B8 checks `$AF` = $F4 and `$E4` = 1. Then it ends the stage with result 0, which the main program ($C691, $C71A) treats as "stage cleared".

To test: watch `$E4` = 1, and `$BC` (stage number) go up after the buttons in a stage.

Seen in MesenCE (26 December 2026): MUSIC, SOUND TEST UTILITY PRESENTED BY HIRO. opened.

Seen in MesenCE (26 December 2026): `$E4` = 1 after the code. In LEVEL 01 the five buttons, held while the ball was moving, ended the level: `$BC` = 1 and the screen YOUR PASSWORD came. They do nothing before the level has really begun.

The routine that reads the buttons is mostly called through $C07C and $C07F (25 places). Besides the two codes above, no place was found that wants an unusual combination.
