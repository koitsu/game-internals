# Super Dyna'mix Badminton (J)

Super Dyna'mix Badminton (Japan).nes

- MD5: d864e9127aca1dc268a945721c28c45c
- SHA1: ef5fad0c5297942e5f7776e536d19440cd857440
- SHA256: 45d221718044521488d2ff1f25bf5bb353a987b608ee3b0cfe156e2f819afb5f

## Secrets

### See the ending at once

1. Choose a court and **1P SINGLES GAME**, then a boy or a girl. With **Right** and **Start** choose **CONTINUE**. The letters A to P appear. A password has four letters.
2. Enter **B O M P**: **Left** and **Right** move along the letters, **A** enters one and goes to the next place.
3. Press **Start**. The game says that the password is wrong.
4. Within about one second, press **A** and **B** together on **controller 2**. The ending of your player starts.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $809A, RESET $8002, IRQ $809A.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: not found by the scan.

### Secret: password BOMP

Correction: the buttons were found by hand. The controllers are read at bank 0 $84C7; new presses of controller 2 are in `$19`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 0 $8A10, while the message for a wrong password is shown (`$0322` counts 64 frames): `lda 19; cmp #C0`. Both buttons must be new in the same frame. Then the password `$0712`-`$0715` is compared ($83BA) with $8A40 `E5 F2 F0 F3` = BOMP. If it is right, `lda #08; jmp $8556` sets `$11` = 8 (table $8593, $A237), the same as after winning everything ($A0BC).

To test: watch `$11` = 8.

Seen in MesenCE (26 December 2026): BOMP was typed with the controller, then Start, and about 20 frames later A and B on controller 2 in the same frame: `$11` = 8 and the winner stood on the platform with CONGRATULATIONS.

### Other places

- New presses of controller 1 are in `$18`, held ones in `$1A` and `$1B`; in a match they are copied to `$14` and `$15`. Only menus, the pause ($8114) and the play use them.
- 0:$9D22 compares the points of both sides (`$0381`-`$0384`) with the pairs at $9DA3, a rule of the match.
