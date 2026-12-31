# Bad News Baseball (U)

Bad News Baseball (USA).nes

- MD5: d8ca2b29417afe17da44f7d317a4a976
- SHA1: 66c397214a3cf1a2bf0df2faede1b76eee252f63
- SHA256: 9d408bcfcfea4327b72a0cd664d50ed774801f601ba34fde5e719bda2f62865b

## Secrets

### Girls' teams

You need two controllers.

1. Hold **Up + Left** on controller 1 and **Down** on controller 2.
2. Switch the console on or press **Reset** while you hold them.

All players are now girls, with other pictures and other names (Marcy, Judy, Linda and so on). It does not matter which controller has which button, as long as Up, Down and Left are held.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FFD0, IRQ $FFD8.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$15`/`$16` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$C0F2 joins both controllers (`$15`, `$16`), `and #$EE; cmp #$0E`, and stores 1 in `$71`. Other tables and pictures are used then.

Seen in MesenCE: the names in the list of a team. The Japanese version, [Gekitou Stadium](../../japan/f-j/gekitou-stadium.md), has the same code.
