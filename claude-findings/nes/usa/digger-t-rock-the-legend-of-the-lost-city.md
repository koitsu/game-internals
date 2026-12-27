# Digger T. Rock - The Legend of the Lost City (U)

Digger T. Rock - The Legend of the Lost City (USA).nes

- MD5: f147abbf8f42c50afd739cdfdd6732e2
- SHA1: cce2b9f796729788c0e32cda626a48897c3061eb
- SHA256: 36133f977071255362e31616e2afded650a4fb560526b39b806d38870e0c4809

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $8020, RESET $8018, IRQ $8018.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $8821. Buttons in `$08`, `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
