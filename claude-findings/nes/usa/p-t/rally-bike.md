# Rally Bike (U)

Rally Bike (USA).nes

- MD5: b1b4d34774b6747e8cae53d788a123dd
- SHA1: 1c7ee1ff670edd683f430199fac8ad0cd31c1533
- SHA256: 674851c57f1291267c5dc99180735da90c8b89059775de271a45b8c50097bc18

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C089, RESET $C008, IRQ $D244.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0300`/`$0301`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A + B pressed together on the road counts as neither (bank 7 $E147).
