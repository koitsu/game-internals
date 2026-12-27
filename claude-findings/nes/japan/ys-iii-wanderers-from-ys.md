# Ys III - Wanderers from Ys (J)

Ys III - Wanderers from Ys (Japan).nes

- MD5: 7ee5310ca895d32ada2a363b47ab4614
- SHA1: 69e1c672afdff85411f8b1e774a0947c542dd384
- SHA256: 6ed1249941c66bfc545db92bac543aa063d659c55ff2a15c92fe6b8d63e3e61c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 118, 16x16K PRG, 16x8K CHR. NMI $C110, RESET $E100, IRQ $F9A0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C2A7. Buttons in `$0261`, `$025F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
