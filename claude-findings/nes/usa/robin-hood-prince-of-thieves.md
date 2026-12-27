# Robin Hood - Prince of Thieves (U)

Robin Hood - Prince of Thieves (USA) (Rev 1).nes

- MD5: b419b84314b2c454c64bb363896fc8c6
- SHA1: dcfd9f5651dcda7089adede057a5a46e6051a3ea
- SHA256: 7ee8f73e18c6cfa41348f900a2c09069aa3c4cbc2818ccfdbe599e8edcc8c2ed

Robin Hood - Prince of Thieves (USA).nes

- MD5: badef2dd8ae3291e8dd57eb69a9dffd9
- SHA1: 85ce811f0e233a08a99de19c36e0979eb3701220
- SHA256: 6ba2f690f13a6622bc9fcf960b1a03c389dc25957aa87ef1865d938289565d30

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C02F, RESET $BFB0, IRQ $FFDB.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 10 $81E9, bank 15 $E9E7. Buttons in `$07A1`, `$10`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C02F, RESET $BFB0, IRQ $FFDB.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Robin Hood - Prince of Thieves (USA) (Rev 1).nes`.
