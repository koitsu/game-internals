# King's Knight (J)

King's Knight (Japan).nes

- MD5: 32c97a2a256d6325def983d5c258a1b0
- SHA1: 3df752354002b2537039231c3ca81280b342737a
- SHA256: 209ffaa8f3ddc35a66c71204b845f5d53a2ac19b9bcd6730c9acd14997c4a68f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $BF25, RESET $B160, IRQ $BFAE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $BF7C. Buttons in `$27`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
