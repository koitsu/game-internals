# Chris Evert & Ivan Lendl in Top Players' Tennis (U)

Chris Evert & Ivan Lendl in Top Players' Tennis (USA).nes

- MD5: 2a4e5126756f6ea127a3f519d1d877f0
- SHA1: 6f58fddf87c643c4daf39d5c6fcc673e4ff83d63
- SHA256: ff3852449937aba5d9b8a8725591cac17f302456c72a77000d0b5bf9ad295851

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F918, RESET $FFBE, IRQ $F9E5.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$1C`/`$21` held, `$1E`/`$22` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All button uses that were found are ordinary. The password check was not read for special words.

### Leftover: hidden copyright message

With A held on controller 2, the buttons Up, Down, Left, Right, Up, Left, Down, Right on controller 1 would show COPYRIGHT 1989 HOMEDATA (bank 5 $A3B6, table $A45A, `$05A9` = 2). It is switched off: the game calls $A3B5, a single return just before this code, and no caller of $A3B6 was found.
