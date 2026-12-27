# Shougi Meikan '92 (J)

Shougi Meikan '92 (Japan).nes

- MD5: b4abfbaa6c145fefe9350f131279c016
- SHA1: 52ddddea64a9d27214ccaafda330075a97244074
- SHA256: 7f9bdeeffb4dd176390bb84fb353e3ac041987d6224a66825a9201307bcc2217

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $A100, RESET $E100, IRQ $A21D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 14 $A4A2. Buttons in `$00`, `$18`, `$01`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
