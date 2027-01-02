# Jongbou (J)

Jongbou (Japan).nes

- MD5: f4fde8dce1b086c9edeaf076c6a6b226
- SHA1: 9f79007edb6a1713ea1155a8fdd9a9b986ba3c10
- SHA256: ecb39bdb8681d0b30db73dcbda9d6f1fdac577fa5f578873492583f416d3e96a

## Secrets

### Continue

1. Play and lose. Reach at least the second stage, or you will not see a difference.
2. On the title screen press **Up, Down, Left, Right** on controller 1, and nothing else.
3. Press **Start**. You go on in the stage where you lost.

A wrong press spoils the code until the title screen is started again.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0D1, RESET $C008, IRQ $61E3.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $C29B. Held buttons in `$37` (controller 1) and `$39` (controller 2). `$FA` holds the third input of the expansion port, for a paddle; if it is not 0, `$39` is its position ($EE0E).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Title code: Up, Down, Left, Right

On the title screen press **Up, Down, Left, Right**. Bank 7 $C575 compares them with the table $C653 (`08 04 02 01`); a wrong press sets the counter `$5A` to $FF and closes the code.

Select and Start are left out of the comparison (`and #$CF`). With all four, `$5A` = 4; see below for what it does.

### Read again in the code (26 December 2026)

**The code is a continue.** With `$5A` = 4, bank 7 $CFEE and $D025 leave out the part that sets the stage number `$06EF,x` (1 to 36) back to 1 and clears the score. So the stage of the last game and its remaining pieces stay. After power-on there is no last game; that is why an earlier try showed no difference.

To test: lose in stage 2 or later, note `$06EF`; title, code (`$5A` = 4), Start: `$06EF` is unchanged. Without the code it is 1.

Seen in MesenCE (26 December 2026): `$06EF` was set to 5 by hand on the title. With Up, Down, Left, Right (`$5A` = 4) and Start it was still 5 after the start; with Start alone it was 1. A later look showed a stage with another layout than stage 1.

The other uses are ordinary: Select for one or two players ($C560), Start ($DD6B), moving, A to shoot, and the paddle. Reset keeps the record if `$90` and `$91` are $14 and $22 ($C021); it looks at no buttons.
