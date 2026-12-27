# Indiana Jones and the Last Crusade (U)

Indiana Jones and the Last Crusade (USA) (Taito).nes

- MD5: 0ac64c7ad06ec3312f92f800f77643d4
- SHA1: dfaf9d4258e0453dfc6ee63cdc1151815f8d7c76
- SHA256: 96a8dab4df9cb14656cbcab99c49938c78cbae2db9d9f0fa52002e9759f181f6

Indiana Jones and the Last Crusade (USA) (UBI Soft).nes

- MD5: 75ec49e672b8c28cb5b3dddbb7fcdbfa
- SHA1: 04f0d24eb50fe968eed6b429d34a26c3f9ddee47
- SHA256: cd0d9f13238a4fcee8ed03132e701a55315ffdfd955ccf125cbe5cf64ea376d1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $07FD, RESET $FF00, IRQ $FFF9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $DA80. Buttons in `$0D`, `$24`, `$27`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.

### Version: UBI Soft

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FF01, RESET $C014, IRQ $FFD6.

Scanned in the same way. Buttons in `$06`. The addresses can be different from the first ROM.

The addresses above the version sections are those of `Indiana Jones and the Last Crusade (USA) (Taito).nes`.
