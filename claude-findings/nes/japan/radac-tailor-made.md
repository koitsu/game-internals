# Radac Tailor-Made (J)

Radac Tailor-Made (Japan).nes

- MD5: 2eb5302386181d47b6042a4670a01183
- SHA1: 41ae68b359399a802084eab421ba69c7a2da9064
- SHA256: 4b10eac8f2c8707e991c87df796f7bfe85bd40e184b71104ab7c802b8fdcda72

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C003, RESET $C000, IRQ $C006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C49C. Buttons in `$00`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
