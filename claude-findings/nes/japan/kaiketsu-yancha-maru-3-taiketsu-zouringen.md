# Kaiketsu Yancha Maru 3 - Taiketsu! Zouringen (J)

Kaiketsu Yancha Maru 3 - Taiketsu! Zouringen (Japan).nes

- MD5: ae2d3ffa9b68160871eb907d85fcd42f
- SHA1: 6d67ba840f0a0ed487b4f875b3625ff820d6d9c6
- SHA256: 5835723f41de219ae895c6fb66d75183a9221ac25e3f0899d90dfc6b452fa25a

## Secrets

### Stage select

1. On the title screen hold **A + B** on controller **2**.
2. Press **Start** on controller 1 and keep holding A + B until the title goes away.
3. "STAGE 1" appears. **A** on controller 1 raises the number, **B** lowers it.
4. **Start** begins the game there.

Number 8 (it is shown after 7) is by the code no stage: it goes straight to the ending part.

Confirmed in the emulator: STAGE 3 was chosen and began.

## Technical details

Mapper 65, 8x16K PRG, 16x8K CHR. NMI $FBDE, RESET $FF15, IRQ $FF8C.

Status: **read in the code; tried in MesenCE.**

`$37` held on controller 1, `$39` on controller 2, `$38`/`$3A` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 7 $C731 copies `$39` & $C0 to `$53` when Start is pressed; $E0D8 opens the choice at $E0EF when both bits are set. The stage is `$0641`, 0 to 7; 7 jumps to $E7D1 instead.

### Test notes

`$53` = C0; the screen showed STAGE 1 and, after A twice, STAGE 3, and the game went on with that number. A + B on controller 1 did nothing.
