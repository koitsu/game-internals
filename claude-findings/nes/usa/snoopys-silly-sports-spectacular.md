# Snoopy's Silly Sports Spectacular! (U)

Snoopy's Silly Sports Spectacular! (USA).nes

- MD5: 0c5f61b252f5cd026f8ff2ac619295f4
- SHA1: 087147fcf8873544ea62131243fb838e0b9928d0
- SHA256: 70fc39c1a2c6a24ec39733f087f363777a9868f46ad63caf6f6bf0fd4f769b57

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E8E9, RESET $E800, IRQ $F219.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $B353, bank 7 $F253. Buttons in `$1C`, `$F5`, `$1D`, `$10`, `$11`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
