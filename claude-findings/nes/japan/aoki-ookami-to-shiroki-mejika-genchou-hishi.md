# Aoki Ookami to Shiroki Mejika - Genchou Hishi (J)

Aoki Ookami to Shiroki Mejika - Genchou Hishi (Japan).nes

- MD5: 38513ae019e295ad63d838426d1f6527
- SHA1: d791842d6467b429449781e06f97c91b61e8af11
- SHA256: 0869c82467f00daa0d6fea48406bb41818ae42b06273409fdee214609ccb60ee

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 5, 32x16K PRG, 32x8K CHR. NMI $F60C, RESET $F500, IRQ $FE9C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 31 $F9C1. Buttons in `$95`, `$96`, `$97`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
