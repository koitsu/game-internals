# Solar Jetman - Hunt for the Golden Warpship (U)

Solar Jetman - Hunt for the Golden Warpship (USA).nes

- MD5: cb0b2214d0b86eb73546993993b898c2
- SHA1: 54cfee24356a5693d1019b4d8c757354e9e9bf79
- SHA256: 6bf88aff6b5a87e2b91c0638edcff9694c8765bb656710e0264ce84355600ec0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 16x16K PRG, no CHR ROM. NMI $FFE3, RESET $FF88, IRQ $FF78.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9608. Buttons in `$18`, `$19`, `$05`, `$04`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 0 $8059: "ZIppO"
