# Pinball Quest (U)

Pinball Quest (USA).nes

- MD5: 38947cf48384dafee7ede5d5a10cbf3a
- SHA1: affff44070c037adc9a907ed1293ec96068d5a8a
- SHA256: 50c20528b4cb345a2d90b04bc16dff6c846a904b56570bebcb261562ec1f134b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C4B7, RESET $FFC0, IRQ $C5D7.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CDB3. Buttons in `$81`, `$7A`, `$7C`, `$7D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
