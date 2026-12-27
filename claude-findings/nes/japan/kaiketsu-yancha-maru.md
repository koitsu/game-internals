# Kaiketsu Yancha Maru (J)

Kaiketsu Yancha Maru (Japan).nes

- MD5: 09edc00a5cca82c029984efeeda95896
- SHA1: 06fa9e97fa1c7bccea072d7b442cc40a2acc28ca
- SHA256: a15fb4bc491f65b4ea23cdedde3c93a6192c5e0db548e7d547cbab353c805b61

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 97, 16x16K PRG, no CHR ROM. NMI $8020, RESET $8026, IRQ $8026.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 8 $ABE9, bank 15 $D0D2. Buttons in `$57`, `$0408`, `$040E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
