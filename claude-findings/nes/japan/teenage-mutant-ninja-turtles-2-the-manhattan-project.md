# Teenage Mutant Ninja Turtles 2 - The Manhattan Project (J)

Teenage Mutant Ninja Turtles 2 - The Manhattan Project (Japan).nes

- MD5: 3df526ebc53c4a889ca7ffbb2603b164
- SHA1: ace1632cf755ca80e44f8538feade930319a353e
- SHA256: b9b56e3e400a395cef56fcad58e4015cbb2e4c965fe593f8a75d3e6f93d50d6d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 25, 16x16K PRG, 32x8K CHR. NMI $F8F9, RESET $F88B, IRQ $00E3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FA29. Buttons in `$08`, `$0A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
