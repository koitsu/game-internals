# Dr. Jekyll and Mr. Hyde (U)

Dr. Jekyll and Mr. Hyde (USA).nes

- MD5: 227f103fd1c00e9e7dc69ed726c9da2f
- SHA1: ef507e1b672593e68c655c35b6211f10d979064d
- SHA256: fc9f83df8e71954941d781289c4b8486c53fccfaa85a2c5c9d065df624c917a6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $D0FF, RESET $D066, IRQ $D257.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DE72. Buttons in `$20`, `$1E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
