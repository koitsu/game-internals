# Trog! (U)

Trog! (USA).nes

- MD5: d256518393b65baafbddacc1618e10a6
- SHA1: 72c4a17f5f9cd75d6b6407b001558530711184a3
- SHA256: cd861303a5cfe9c93026351725215847660165280287bf511baaaf78811d7061

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $F008, RESET $C06F, IRQ $C06F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $85ED, bank 5 $865D. Buttons in `$2E`, `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
