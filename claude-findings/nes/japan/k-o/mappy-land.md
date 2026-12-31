# Mappy-Land (J)

Mappy-Land (Japan).nes

- MD5: 6147e0d9edf2cbec06539a01a6a76e02
- SHA1: 2318fc3587541a3011c2f49dfa9409d147922905
- SHA256: d12bcda317d22f92f848cfa4f47760e9dafaadf17ddffc4759a9647e9e555ab6

## Secrets

### Round select

1. Wait for the title screen. Do not press Start.
2. On controller 1 press **Up, A, Down, B, Left, A, Right, A**, one at a time. Let go of each button before the next one.
3. Press **Select** and **Start** together.
4. The screen ROUND SELECT opens. **Select** moves the marker, **Start** begins the round.

After a wrong button the code does not work until the menu comes again. The [American version](../../usa/k-o/mappy-land.md) does not have this code.

Confirmed: tried in the emulator.

## Technical details

Mapper 206, 8x16K PRG, 4x8K CHR. NMI $062D, RESET $FFD0, IRQ $EE72.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 6 $A67A. held `$43` (1), `$44` (2).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: round select

On the menu after the title screen press **Up, A, Down, B, Left, A, Right, A** on controller 1, one at a time, letting go of each ($F791, table $F7B4).
Then press **Select and Start together**. A screen with the words **ROUND SELECT** opens ($F73E, text $FB4D). Start leaves it.

A wrong button blocks the code until the menu is built again. The [American version](../../usa/k-o/mappy-land.md) does not have this code.

Seen in MesenCE (26 December 2026): entered on the title screen, without pressing Start first, the code opens ROUND SELECT with ROUND 1-1, 2-1, 3-1 and 4-1. Start begins the round.
