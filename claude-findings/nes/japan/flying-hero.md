# Flying Hero (J)

Flying Hero (Japan).nes

- MD5: cb6be4f71fb19caee5cc5a6915ea3682
- SHA1: 8f8a362906e1430b017b184e4e23b3ba8ef1f061
- SHA256: 9381c36b68b5fef106358bb8912510f09988c55a61029981f8246ceed5fcf689

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D85D, RESET $D9FD, IRQ $DA50.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E72D. Buttons in `$95`, `$96`, `$1A`, `$1B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
