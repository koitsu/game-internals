# Kage no Densetsu (J)

Kage no Densetsu (Japan).nes

- MD5: 3d2367d7faee10e8ec9481cda4c7ce46
- SHA1: bae8cf567e22998960b14f985e10e9582e8953b1
- SHA256: 9744c58d24fed60bb6faad4fa7104ed5b99e24d413a339f5cfadb01d704c3d80

## Secrets

### 10 lives

You need two controllers.

1. Hold exactly **A + B + Select + Start** on controller 1 and exactly **A + B** on controller 2.
2. Press **Reset** or switch the console on. Then let go.
3. While the title picture is still scrolling in, hold exactly **A** on controller 1 and exactly **B** on controller 2.
4. Start the game with 10 lives.

Confirmed: tried in the emulator.

## Technical details

Mapper 87, 2x16K PRG, 2x8K CHR. NMI $88B2, RESET $8000, IRQ $88B0.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$0103` controller 1, `$0104` controller 2, held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### 10 lives

$8028 `lda $0103; cmp #$0F`, $802F `lda $0104; cmp #$03`: `$0151` = 0. Then $8A67-$8A73 `cmp #$01` / `cmp #$02`: `$2B` = 10. It ends with the scrolling ($8A93).

Seen in MesenCE (2026-12-26): `$2B` = 10.

The American version, [The Legend of Kage](../../usa/k-o/legend-of-kage-the.md), has the same code.
