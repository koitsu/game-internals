# Igo Shinan '94 (J)

Igo Shinan '94 (Japan).nes

- MD5: 8e6e304ede55ecaac5abe433858c7f5f
- SHA1: 1b8616cc0f9eade14369e7854a68cf9019ec4167
- SHA256: d437251a778bb5bfed11ab7f295c0baf99b8729eac4877c115545a106274d315

## Secrets

### Switch the music off

Press **Select**. The music stops. Press it again and it comes back. Nothing on the menu says so; we do not know if the manual does.

Seen in the emulator in the memory of the game; we did not listen to it.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C200, RESET $FFC0, IRQ $C100.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $C5F0. Held buttons in `$2E`, new ones in `$2F`. Controller 2 is not read.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $E57C: a new Select changes `$7F` between 0 and 1. While it is 1, no music is started (`$0300` and `$0301` = 0); otherwise the number of the music comes from `$7E`.

Seen in MesenCE (1 January 2027): `$7F` changed between 0 and 1, and the number of the music `$0300` between 2 and 0, in the menu. Without Select they did not change.

The other uses are ordinary: moving the arrow in the menus and on the board, A to confirm, B to go back, and Up and Down to enter a number of four digits ($E6A8). Reset looks at no buttons.

The four games [Igo Shinan](igo-shinan.md), ['92](igo-shinan-92.md), ['93](igo-shinan-93.md) and ['94](igo-shinan-94.md) were compared. ['91](igo-shinan-91.md) and the first game have no such test of Select.
