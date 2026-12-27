# Space Invaders (J)

Space Invaders (Japan).nes

- MD5: 3855a49039c032fcde060deaf789a600
- SHA1: 5f37a5dcac8724a12ec4d1eed3c395db98ebac7b
- SHA256: 8a85878dd6bd24627c052edaf236f0ac4ae830a485c4e6aca2e53debd173c1f6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $83B1, RESET $8000, IRQ $843C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C640. Buttons in `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
