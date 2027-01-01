# Castelian (U)

Castelian (USA).nes

- MD5: cf3eb129764882d7b61fd4894eb5ac74
- SHA1: 73bda3b67a8d0ae67a0cca24676497c0cb636a0e
- SHA256: a32a26ec2d7436bfc6794bf4c87ca1a1c35c017988ceda0e44c78b66a2b743e2

## Secrets

### Hidden copyright notice

1. Lose all your lives.
2. While the words GAME OVER and your score are shown, hold **A + Select + Up** together until the screen changes.
3. The text COPYRIGHT TRIFFIX 1991 appears. It is not a cheat.

Confirmed: tried in the emulator.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C008, RESET $C154, IRQ $C991.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $CD02. Buttons in `$22`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden part after GAME OVER

After the GAME OVER screen the program jumps to bank 3 $B85A, reads the pad once and compares it with **A + Select + Up** (`$A8`, $B86D). An earlier version of this file took this for the pause and gave the address `$B49E`. A test for B at bank 7 $CA1F has no effect: both ways lead to the same place.

The 30 bytes that the program decodes (exclusive or with $55) are the hidden text **COPYRIGHT TRIFFIX 1991**. So the combination shows a copyright notice, it is not a cheat. 

Seen in MesenCE (26 December 2026): with the three buttons held during GAME OVER, the text COPYRIGHT TRIFFIX 1991 filled the next screen.

### A combination without effect

Bank 7 $C911 also looks for A + B + Down + Left held together, but the instructions behind it only load three values that are never used. So nothing happens. It is probably a rest of a test function; the Japanese version has it too. From the code only.

The pause is on Start here (bank 7 $C601, bank 6 $8362), on B in the Japanese version.
