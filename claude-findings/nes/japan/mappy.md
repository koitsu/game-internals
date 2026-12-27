# Mappy (J)

Mappy (Japan).nes

- MD5: 9b805ec23480a676dc6538b5a927d7cd
- SHA1: b808a6a7aee80097406c5fba7867018b7748d36e
- SHA256: 55c329a225849af40c4b839ff59ea977f640124e4df08c467131126d483e6725

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C2EF, RESET $C031, IRQ $C304.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C24B. Buttons in `$10`, `$11`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
