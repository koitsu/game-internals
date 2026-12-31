# Adventures of Lolo (J)

Adventures of Lolo (Japan).nes

- MD5: 160f9864703b7044c825c7d07866456c
- SHA1: 1f375158543ef16b651b177ba606081faccf2b4d
- SHA256: 200080cd9879ad4accb2ebaaf35851b46ee64e2d0d772c3323af97e021d8e091

## Secrets

### Change the buttons

1. On the password screen enter **CSTM**.
2. The screen CUSTOMIZE KEY ASSIGNMENT opens.
3. Choose POWER or SHOT with **Up** and **Down**. Change its button with **Left** and **Right** (A, B or Select).
4. Press **Start** to go back with the new setting.

Confirmed: tried in the emulator.

### Four extra rooms

These rooms are not part of the normal game.

1. On the password screen enter **PROA**, **PROB**, **PROC** or **PROD**.
2. The screen shows the word PRO instead of a floor number, then the room opens.

Confirmed: all four were tried in the emulator. Each opens a different room.

The [American version](../../usa/a-e/adventures-of-lolo.md) has neither of these secrets.

## Technical details

Mapper 4, 2x16K PRG, 4x8K CHR. NMI $D087, RESET $FFEF, IRQ $D0FD.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 1 $D05F. held `$08`/`$09`, new `$0A`/`$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: password CSTM opens a button setup

Enter **CSTM** as the password. Instead of a room you get a screen named CUSTOMIZE KEY ASSIGNMENT, with POWER and SHOT ($9455 compares with $94ED, then $9557).
Up and Down choose the line, Left and Right change the button for it (`$7B`, `$7C`: A, B or Select), Start goes back with the new setting.

### Secret 2: passwords PROA, PROB, PROC and PROD

Enter **PROA, PROB, PROC or PROD**. They set the room number `$78` to 53, 54, 55 and 56 ($9465-$947B). The game's 50 normal rooms have the numbers 0 to 49,
so these are **four extra rooms** outside the normal game. $97CA and $972C treat numbers from 53 up separately, so the program knows them as something special.

The letters were read with the game's own letter table ($88F3: A = 41, then on in decimal, Z = 66).
The [American version](../../usa/a-e/adventures-of-lolo.md) is another game with other rooms and has neither of these.

Seen in MesenCE (26 December 2026): CSTM opens CUSTOMIZE KEY ASSIGNMENT, and the button for POWER could be changed. **PROA and PROD** show the word PRO instead of a floor number and then open two different rooms (`$78` = $35 and $38). PROB (`$78` = $36) and PROC ($37) do the same, with two more rooms.

### Other checks

Rooms have ordinary passwords of four letters with a check value ($9489).

### Reset

No reset trick.
