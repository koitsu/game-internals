# Jajamaru Ninpou Chou (J)

Jajamaru Ninpou Chou (Japan).nes

- MD5: 7511ba5323eb4a79cbe57139ddd6a881
- SHA1: ab56c716922b22046e9d756885df4d25da20e0ad
- SHA256: 1c1bb97e6a22ed66a3d06fa60059aa552b1a2c4109b90e841c18d2ce56dd5fc2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 75, 8x16K PRG, 16x8K CHR. NMI $C014, RESET $FFE0, IRQ $C02B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C65B. Buttons in `$0607`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
