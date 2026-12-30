# Chip 'n Dale Rescue Rangers (U)

Chip 'n Dale - Rescue Rangers (USA).nes

- MD5: 5b36cb8f2ebaac205b9b72e5c8a80dec
- SHA1: 8f99e72354ed75469290d3f997cff6c9e393a781
- SHA256: 8d5e3d9ce20fa0a61b23e93dbc975606803f2d5e7a264514b02b96f832a63181

## Secrets

### Give up a life

Useful only when you are stuck.

1. During play press **Select**. The status screen opens.
2. Press **A + B** together, both in the same moment and nothing else.
3. The question GIVE UP? appears. Choose YES with **Left** or **Right** and press **A**.
4. With two players, choose the character and press **A**. (**B** cancels.)

The character loses a life and comes back after about two seconds.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, PRG 8x16K, CHR 16x8K. NMI `$C000`, RESET `$FFE0`, IRQ `$FFE0`.
Status: **from code; the menu was run in MesenCE.**

Pad routine `$C162`: new `$14` / `$15`, held `$16` / `$17` (pad 1 / pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden "GIVE UP?" menu: Select, then A+B

Select during play opens the status screen (`$8900`, bank 2). While it is open, `$89C9` tests
for **A and B newly pressed in the same frame**, with nothing else. That opens a `GIVE UP?`
question with NO and YES (`$A597`, letters at `$A67F`):

1. Left / Right chooses; the cursor starts on NO. A confirms.
2. After YES, choose the character in a 2-player game. A confirms, B cancels.
3. `$54,x` = `$0A` for that character: they lose a life (`$D1FB`) and come back after about
   two seconds (`$D231`).

It is a way to lose a life on purpose, for example when stuck. It gives no advantage.

Seen in MesenCE: the GIVE UP? question appears. After YES the lives go from 2 to 1, and Chip comes back.

### Other checks

| Where | What |
|---|---|
| `$C77B` | Start = pause, Select = status screen |
| `$A000` (bank 2) | title menu |
| `$A06C` (bank 2) | choose Chip or Dale |
| `$D187` | continue / end menu |
| `$92B3`-`$949A` (bank 2) | story text, Start skips |
| `$C1A0` | removes impossible direction pairs |

No passwords, no other codes. Reset clears RAM; no button check, no warm-boot signature.
