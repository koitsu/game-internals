# Pro Yakyuu - Family Stadium '88 (J)

Pro Yakyuu - Family Stadium '88 (Japan).nes

- MD5: bbe8d8e62696f6c8b5d197217956d4b8
- SHA1: 8c22d4baa77f2adb666c9e7b5ac2b5ce3d8d3020
- SHA256: 613fd1e594cbe4173e3813d9cab4adaa2b720aa93b78c02d4277ea658d232aca

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F069, RESET $F000, IRQ $F000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F9BD. Buttons in `$01C6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
