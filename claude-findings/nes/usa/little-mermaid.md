# The Little Mermaid (U)

Little Mermaid, The (USA).nes

- MD5: 79229d79aadd0b676342257f9b23de7d
- SHA1: b476b6328c2fe02f6151ca691f495fe1a860aee5
- SHA256: 53f317fa80e0ab4b3563e88f709c8ebddb6c8e3c5d00341e38a6d12f327ff55d

## Secrets

### No damage

1. On the title screen hold exactly **A + B + Right** on controller 2.
2. Press **Start** on controller 1.
3. A menu appears: NORMAL and NO DAMAGE. Choose with **Left** and **Right**, and press **Start**.

The menu and the choice are confirmed in the emulator. That hits really do nothing afterwards was not tested.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $FEC0, IRQ $C000.

Status: **read in the code; tried in MesenCE.**

`$14` new, `$17` held on controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 7 $F393: with Start new in `$14`, `$17` is compared with $C1; if it is equal, the menu at bank 6 $AC00 follows. The choice is in `$BB` (1 = NO DAMAGE).

The American and the Japanese version have the same code at different addresses.

### Test notes

Seen in both versions: the menu, and `$BB` = 1 after choosing NO DAMAGE.
