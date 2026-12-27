# Silent Service (U)

Silent Service (USA) (Rev 1).nes

- MD5: 10484a3f928380c0bed89896745770c4
- SHA1: 2f77c5b9d337ab7a82204f8d9bb7f49ab137bea7
- SHA256: 45bcfdd3d5f86d6773f986952b86f707176b38043e498c23cb31a4741dc4ca5a

Silent Service (USA).nes

- MD5: bcd31ef5085c3caa5e154de621b28421
- SHA1: 5ca18bd9ac62e71f523abf30048469a06abfe94b
- SHA256: bf012468d9c48912b9fce756d8a06ed4772d32a495fb5c6cfb43df9efc8d676e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $ED89, RESET $C020, IRQ $EDAF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DFC6. Buttons in `$48`, `$49`, `$4A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 2, 8x16K PRG, no CHR ROM. NMI $ED89, RESET $C020, IRQ $EDAF.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Silent Service (USA) (Rev 1).nes`.
