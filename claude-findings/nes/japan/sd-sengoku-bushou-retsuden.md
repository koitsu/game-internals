# SD Sengoku Bushou Retsuden (J)

SD Sengoku Bushou Retsuden (Japan).nes

- MD5: a35c2054e64f86d7c282d55147ef6d38
- SHA1: f2a77d9c6effb43d61e1bdcefbe7c89dccc53ab9
- SHA256: 250a7582c0616b2381b9c0956bcf51c3690ff1cab7daaff48203984e4fc5f22c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CCB9, RESET $FE00, IRQ $FF26.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C82D. Buttons in `$46`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
