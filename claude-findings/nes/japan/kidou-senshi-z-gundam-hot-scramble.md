# Kidou Senshi Z Gundam - Hot Scramble (J)

Kidou Senshi Z Gundam - Hot Scramble (Japan) (Final Version).nes

- MD5: 9b1b05dc8ba94590887a37b68d7b65e1
- SHA1: 704f72d9e267436e701d7931a0c7648202877a60
- SHA256: a3de0497da44d1b91e76f1a935dbd19c5b1c84314816ee88f91c05db0128e275

Kidou Senshi Z Gundam - Hot Scramble (Japan).nes

- MD5: 3818b61edfd997c4cdb47b859e392e28
- SHA1: 58d8054fcc226c62d9de2744dac615d3df98b1dc
- SHA256: 37e73baf60ddeb43c1c74164fd6ef63348bbf356663a8c148d511cae2c4af40a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $BA52, RESET $B94A, IRQ $FFF7.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $BA98. Buttons in `$0C`, `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 66, 8x16K PRG, 4x8K CHR. NMI $FD3F, RESET $FC9E, IRQ $FE6E.

Scanned in the same way. Buttons in `$1E`, `$1B`, `$22`. The addresses can be different from the first ROM.

The addresses above the version sections are those of `Kidou Senshi Z Gundam - Hot Scramble (Japan) (Final Version).nes`.
