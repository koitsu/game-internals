# Jordan vs Bird - One on One (U)

Jordan vs Bird - One on One (USA).nes

- MD5: 82a782783264785b811b6256439cc142
- SHA1: 9938360094d7f71660e2b4776a6b4357d8f47e0c
- SHA256: 6f570a624cd1bf938cc9ce31266a6061b6cc7073b36e5188a279163575fe1514

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C079, RESET $C000, IRQ $C077.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F3CD. Buttons in `$0E`, `$0D`, `$10`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
