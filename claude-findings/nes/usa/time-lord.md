# Time Lord (U)

Time Lord (USA).nes

- MD5: 50ca78adf8ace2befcc47de9f6bf60a9
- SHA1: d851e1b8d20292cc6650d9692cc26657bae896c9
- SHA256: d8ac2828118c8375de841e20a5384b7bdaa9184bb668bc3a2625f0d638f4d8ff

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FF68, RESET $8025, IRQ $FF30.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $B139. Buttons in `$0C`, `$0D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
