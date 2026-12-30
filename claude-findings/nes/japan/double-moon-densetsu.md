# Double Moon Densetsu (J)

Double Moon Densetsu (Japan).nes

- MD5: c571b1a13ce14b71d267057504dce8bb
- SHA1: dde51c9d93e98cc362c496be49fbbf4ec3f12627
- SHA256: 6219e5738f5dd05d306772485d9bf47b34cdb31ae5f16523141244e6a173985d

## Secrets

### A girl as the hero

You need two controllers. In the first menu hold **A** or **B** on **controller 2** while you choose the line for a new game with controller 1. The hero has the figure of a girl, and some texts are different.

Partly confirmed: the game accepted the button in the emulator. The figure and the texts come from reading the code; the first scenes looked the same.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C0C6, RESET $FF40, IRQ $FD24.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$051C`/`$051D` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 20 $8ECD `lda $051D; and #$03` sets bit 2 of `$05DC`. Used at bank 18 $B6D7 (figure $0D instead of 0), bank 21 $8860 and bank 17 $864F, $873B.

Seen in MesenCE: `$05DC` = 4, and 0 without the button.
