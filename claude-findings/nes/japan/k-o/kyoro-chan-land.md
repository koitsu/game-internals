# Kyoro-chan Land (J)

Kyoro-chan Land (Japan).nes

- MD5: 1dd5b3e123c2a338f72ded8bd10ea99f
- SHA1: 00cbb243d979458922a5e353e5e76edfe6cb2b08
- SHA256: 17b7899dd67228bd804925ec4497b7af50628a93fa06f49d512079411b018534

## Secrets

### Hidden copyright notice

1. Lose all your lives. If the game asks CONTINUE, press **B** for no.
2. While GAME OVER and your score are shown, hold **A + Select + Up** together until the screen changes.
3. The text COPYRIGHT TRIFFIX 1991 appears. It is not a cheat.

The American version (Castelian) has the same.

Confirmed: tried in the emulator.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C008, RESET $C163, IRQ $FE64.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $CE07. Buttons in `$22`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden part after GAME OVER

After the GAME OVER screen bank 3 compares the pad with **A + Select + Up** (`$A8`, $B86D and $B49E). An earlier version of this file took this for the pause. The American version (Castelian) has the same.

The 30 bytes that the program decodes (exclusive or with $55) are the hidden text **COPYRIGHT TRIFFIX 1991**. So the combination shows a copyright notice, it is not a cheat. Read from the code (bank 3 $B539).

Seen in MesenCE (26 December 2026): with the three buttons held during GAME OVER the next screen showed COPYRIGHT TRIFFIX 1991. Without them the title came back.

### A combination without effect

Bank 7 $CA1F also looks for A + B + Down + Left held together, but the instructions behind it only load three values that are never used. So nothing happens. It is probably a rest of a test function; the American version has it too. From the code only.

The pause is on B here (bank 7 $C614, bank 6 $8362), on Start in the American version.
