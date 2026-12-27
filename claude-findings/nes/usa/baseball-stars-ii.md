# Baseball Stars II (U)

Baseball Stars II (USA).nes

- MD5: 2bdc5eba8630933853fd1f7e0cf73233
- SHA1: 9c48123f64c2984349aabe7fbc3bc1d878e490f7
- SHA256: 2469544028040da40d81f531e4346d9c062c45968fc6ec3a2dae33b47aed8cf9

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $F71B, RESET $F2DE, IRQ $F7B7.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FAE2. Buttons in `$91`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
