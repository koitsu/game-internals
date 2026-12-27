# Yie Ar Kung-Fu (J)

Yie Ar Kung-Fu (Japan) (Rev 1.2).nes

- MD5: 302b5615b9d48f1db818e492114262bf
- SHA1: c24d3db34f7ec1373df0617abdfaf9ba85172455
- SHA256: 4ea66d2bb37ccb80f5edeba0c0d4e728f6669a30ec6e4567b46b84e2ee277a3e

Yie Ar Kung-Fu (Japan) (Rev 1.4).nes

- MD5: 4355eb276492b28ace1c4b86a339a0c2
- SHA1: d07be428cf7d198453f4942f5288a05fd55720dc
- SHA256: e79e9e6c4c108dc77aed199c011a71fd93acf8d9ad0e7a5623bc1ea07f6bff00

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C06F, RESET $C00F, IRQ $C103.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C550. Buttons in `$05`, `$84`, `$85`, `$87`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: Rev 1.4

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C070, RESET $C010, IRQ $C104.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Yie Ar Kung-Fu (Japan) (Rev 1.2).nes`.
