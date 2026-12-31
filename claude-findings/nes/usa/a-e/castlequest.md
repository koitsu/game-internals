# Castlequest (U)

Castlequest (USA).nes

- MD5: af65aaca01fd64ddfb666b998d5ba741
- SHA1: 7f81fe928d1213d98787f921d46d07ae1113e1d7
- SHA256: 6ef9b958929ecbe7f26948ccbee17dedad44ce2ad0a05ac5248670a1f4b6aae1

## Secrets

### Menu on controller 2

Useful when you are stuck. It may be in the manual.

1. During play press **A** or **B** on controller 2. SUB COMMAND opens.
2. **Up** and **Down** on controller 1 choose a line, **A** or **Start** takes it.

RESET and BACK take you back to an earlier state and cost a life. GAME goes on playing.

Confirmed in the emulator: the menu opens. What the lines do comes from reading the game's code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C569, RESET $8225, IRQ $C6B8.

Status: **from code; the menu was opened in MesenCE.**

Buttons: `$0775` controller 1, `$0776` controller 2. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 1 $F9B9: new A or B in `$0776` (controller 2), called from bank 0 $82B4. The same menu is in [Castle Excellent](../../japan/a-e/castle-excellent.md), where it also has LOAD and SAVE.
