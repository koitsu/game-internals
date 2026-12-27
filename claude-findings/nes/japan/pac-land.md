# Pac-Land (J)

Pac-Land (Japan).nes

- MD5: d283962c3fd80fa0e47a2dfe530d8866
- SHA1: 846863589651192b6a65a27f5503ed109200478d
- SHA256: 41a6a4f56d9d7c6662a83a6f58a150fa7d621736e3ac6dff572a9085c84c8126

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $CF88, RESET $8052, IRQ $CF88.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $D0C3. Buttons in `$28`, `$29`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
