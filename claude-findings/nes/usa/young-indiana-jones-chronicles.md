# The Young Indiana Jones Chronicles (U)

Young Indiana Jones Chronicles, The (USA).nes

- MD5: 0f4ec45a2e1989dae2c852dae8acc472
- SHA1: ceb24c9f023864488c0057ac9b827c19a5e16799
- SHA256: 4e6ee20cb4ba8cdbb7de5704121100d2e9c5656bced3f25e6e4f8c54cf12f32c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F900, RESET $FEC1, IRQ $FB00.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FA40. Buttons in `$F5`, `$00`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
