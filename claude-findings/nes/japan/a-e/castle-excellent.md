# Castle Excellent (J)

Castle Excellent (Japan).nes

- MD5: b1b5bd83febf3ed7aebe2e0827198430
- SHA1: 6c301dee5d45970f34d3a2f3f71f37590643c653
- SHA256: 7646f5c420ca90f780c6e68bee9f52e2713cc2258686a346e89399b6a9751bb3

## Secrets

### Menu on controller 2

Useful when you are stuck. It may be in the manual.

1. During play press **A** or **B** on controller 2. SUB COMMAND opens.
2. **Up** and **Down** on controller 1 choose a line, **A** or **Start** takes it.

RESET and BACK take you back to an earlier state and cost a life. LOAD and SAVE use the tape recorder of the Famicom. GAME goes on playing.

Not tried yet in this version: the same code is in the game, and it works in the American version.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C569, RESET $8225, IRQ $C6B8.

Status: **from code.** Nothing was run.

Buttons: `$0775` controller 1, `$0776` controller 2. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 1 $F9B9: new A or B in `$0776` (controller 2), called from bank 0 $82B4. The same menu is in [Castlequest](../../usa/a-e/castlequest.md).
