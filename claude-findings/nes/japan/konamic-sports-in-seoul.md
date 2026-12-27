# Konamic Sports in Seoul (J)

Konamic Sports in Seoul (Japan).nes

- MD5: e7c0362918ad341efccc67707229f2fa
- SHA1: 71eddec990f0fa9d7f4edb9c424ebd8fb381baa0
- SHA256: 406ff9edc9af732c6247a6c203eff601c6eb5c7ee059aa8952f8084df830aa61

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C047, RESET $C001, IRQ $C11E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CDD6. Buttons in `$6D`, `$88`, `$89`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
