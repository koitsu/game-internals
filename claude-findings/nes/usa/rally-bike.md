# Rally Bike (U)

Rally Bike (USA).nes

- MD5: b1b4d34774b6747e8cae53d788a123dd
- SHA1: 1c7ee1ff670edd683f430199fac8ad0cd31c1533
- SHA256: 674851c57f1291267c5dc99180735da90c8b89059775de271a45b8c50097bc18

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C089, RESET $C008, IRQ $D244.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DA75. Buttons in `$0300`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
