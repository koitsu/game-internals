# The Three Stooges (U)

Three Stooges, The (USA).nes

- MD5: c54ae1805140d18bf912d5f0b72f42c2
- SHA1: 9c4d1e48789f180d2c3126e8a444f3bb75a3f426
- SHA256: 68f2253e2818954234cccb2116755562d226d00b929a6c57031ab628b0ba1099

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E859, RESET $E45F, IRQ $E8DA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CB1E. Buttons in `$C5`, `$C6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
