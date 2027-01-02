# Igo Shinan (J)

Igo Shinan (Japan).nes

- MD5: b4a0c1d23b1fa7339bf84b99278a477f
- SHA1: 7d013527fe4d527c67ec31492f26008079d996d9
- SHA256: 78ffd1ac2f632bb555302480bcc95d8b76a0fa8d5c3818eef162a2b8a779c17f

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $C200, RESET $C400, IRQ $FFF0.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 1 $C5B0. Held buttons in `$2E`, new ones in `$2F`. Controller 2 is not read.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Every use is ordinary: moving the arrow in the menus and on the board ($CBF2 and $DA80; both repeat while you hold a direction), A to confirm or go on, B to go back. Select and Start only leave one page ($DDA2), like A and B. Reset looks at no buttons.

The four games [Igo Shinan](igo-shinan.md), ['92](igo-shinan-92.md), ['93](igo-shinan-93.md) and ['94](igo-shinan-94.md) were compared. The later three let you switch the music off with Select; this one does not.
