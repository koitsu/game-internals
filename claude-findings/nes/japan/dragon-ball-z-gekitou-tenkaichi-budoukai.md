# Dragon Ball Z - Gekitou Tenkaichi Budoukai (J)

Dragon Ball Z - Gekitou Tenkaichi Budoukai (Japan) (Datach).nes

- MD5: 137c1fab7d2f79ffbeebd15bcffff234
- SHA1: bdba4eab75ce9dae3e9b5d6573187bfa59f7966b
- SHA256: 17fec54a27a7783c6e36739c00cc7ad1c9447d7788e6458486b169354e9a36fa

## Secrets

### Test of the cartridge

Hold exactly **Select** on controller 1 and **Select + Start** on controller 2 while you switch on. The game checks itself first. With a good cartridge you only notice a short wait.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 157, 16x16K PRG, no CHR ROM. NMI $C115, RESET $C001, IRQ $C257.

Status: **from code.** Nothing was run.

Buttons: `$50`/`$51` controller 1, `$52`/`$53` controller 2. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 15 $C085: `$50` = 4 and `$52` = $0C, sum of the ROM compared with $FFFF.
