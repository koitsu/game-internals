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

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $FF81. Buttons in `$0540`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: title code

Bank 7 $CE6C compares the new presses with the table $CEDB. The result goes to `$25` (table $CED2 `01 01 01`). The text PLAYER NO DAMAGE is still in the game, but it needs bit 7 of `$25`, which is never set.

To test: watch `$25` = 1.

Seen in MesenCE (26 December 2026): STAGE SELECT 1 opened; `$25` = 1. The start of a later stage was not tried.
