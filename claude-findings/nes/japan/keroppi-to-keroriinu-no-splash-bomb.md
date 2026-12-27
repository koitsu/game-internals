# Keroppi to Keroriinu no Splash Bomb! (J)

Keroppi to Keroriinu no Splash Bomb! (Japan).nes

- MD5: cd15679ddbef1ef3d095e41822adcbba
- SHA1: 489dc6cff3a621f448769ca99ed8aca02a692de0
- SHA256: 5dcc2015f216586b14d387a075a604aec81adc835e07c3c30f4e0091fdb4b6ff

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C0DB, RESET $FFD9, IRQ $C149.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C324. Buttons in `$F8`, `$F9`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
