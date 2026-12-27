# America Oudan Ultra Quiz - Shijou Saidai no Tatakai (J)

America Oudan Ultra Quiz - Shijou Saidai no Tatakai (Japan) (Rev 1).nes

- MD5: 219e443583e92cafa49e8aaac8011bfc
- SHA1: 33472d3612c2f5adce442c25c2c31c014210cfc7
- SHA256: 93e28099435cf4c5d205e901183a6c61d3911396f66986847a126dff44430b4e

America Oudan Ultra Quiz - Shijou Saidai no Tatakai (Japan).nes

- MD5: bf635a058134cd024390bbe23712f201
- SHA1: 71d52fea5c98c4a8c9c3b47a91e999ae71143e22
- SHA256: 10585974c7ae9eaf1fab3c891cd54f66ea94b6e13f9aa55fbf9e9641ff7931b4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 31 $E188. Buttons in `$9E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C006, RESET $FFB0, IRQ $C003.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `America Oudan Ultra Quiz - Shijou Saidai no Tatakai (Japan) (Rev 1).nes`.
