# Chris Evert & Ivan Lendl in Top Players' Tennis (U)

Chris Evert & Ivan Lendl in Top Players' Tennis (USA).nes

- MD5: 2a4e5126756f6ea127a3f519d1d877f0
- SHA1: 6f58fddf87c643c4daf39d5c6fcc673e4ff83d63
- SHA256: ff3852449937aba5d9b8a8725591cac17f302456c72a77000d0b5bf9ad295851

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F918, RESET $FFBE, IRQ $F9E5.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FA30, bank 7 $FAEE. Buttons in `$27`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 5 $9547: "ABCDEFGHIJKL"
