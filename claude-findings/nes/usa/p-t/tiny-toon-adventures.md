# Tiny Toon Adventures (U)

Tiny Toon Adventures (USA).nes

- MD5: 5eec30f2589a2b0bc600ee448236f66f
- SHA1: 334396235caeda58a249b41b5e9ef644b10ad744
- SHA256: ac16bac211aba891529a50854556cf22e9f8f3a485002aa62d9f93179edfac8d

## Secrets

### Stage select

1. On the title screen press **A** 3 times, **B** 3 times, **Select** 3 times, then **A** once. Either controller works. If you press a wrong button, start again.
2. Press **Start**. STAGE SELECT opens. **Up** and **Down** choose the stage, **Start** begins.

Confirmed: tried in the emulator.

The [Japanese version](../../japan/p-t/tiny-toon-adventures.md) has a second code that also gives you "no damage". It does not work in the American version.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FE70, RESET $FDB7, IRQ $FA22.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $FF81. `$48` / `$F8` = new buttons of controller 1, `$4A` = held, `$F9` = new of controller 2.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: title code

Bank 7 $CE6C compares the new presses with the table $CEDB. The result goes to `$25` (table $CED2 `01 01 01`). The text PLAYER NO DAMAGE is still in the game, but it needs bit 7 of `$25`, which is never set.

To test: watch `$25` = 1.

Seen in MesenCE (26 December 2026): STAGE SELECT 1 opened; `$25` = 1. The start of a later stage was not tried.

Read again on 31 December 2026: the title compares the presses three times ($CE6C, `$05A6`-`$05A8`), as if there were three codes, but all three pointers at $CED5 lead to the same list $CEDB and all three results are 1. So the American version lost the other codes. Select on STAGE SELECT would switch "no damage" (bank 0 $BF4F, `$07EF`), but only with bit 7 of `$25`. Reset ($FDB7) only looks at `$07FE` / `$07FF` = $71 $9F, the mark that the memory is still good. No other code was found.
