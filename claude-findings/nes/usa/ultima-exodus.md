# Ultima: Exodus (U)

Ultima - Exodus (USA).nes

- MD5: 3b35203e50d14f5a361f259db63d0fb9
- SHA1: 397b85b51bd4681b255020c3ea4586c7b8c6ef65
- SHA256: 48db4deca86150d01de896f313b2754db6ac3babe373f9278cb85afc231e3744

## Secrets

### Skip the opening

1. Hold **B** while you switch the console on or press **Reset**. Hold it until the menu appears.

It has no other effect.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16 x 16K PRG, battery RAM, bank 15 fixed at $C000. Status: **from code; the skip was run in MesenCE.**

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$09` = held, `$0A` = changed since last read. Only pad 1 is read (bank 11 $A500).

### Secret: hold B to skip the intro

Hold **B** on pad 1 at power-on or Reset, until the menu appears.

```
C0D6  lda $09
C0D8  and #$40      ; B held?
C0DA  bne $C0EB     ; yes: go straight on to the menu
C0DC  ...           ; no: intro/title sequence (bank 14 $B800), then wait for Start
```

The intro code itself never reads the pad, so this is the only way to skip it.
It has no other effect.

Seen in MesenCE: with B held the menu is there after 3 seconds; without it the opening text runs.

### Nothing else found

- Field ($C1D0-$C33E): D-pad moves, A opens the command menu, a new press of B passes the turn.
- Dungeon ($F744-$F800): D-pad moves and turns, A opens the menu.
- Bank 12 menus (load, create, erase, party selection): ordinary cursor handling. Select on
  the party list jumps the cursor to the bottom options.
- Banks 11-13 and 15 wait loops ($E6D8 and copies): wait for one of the buttons in `$9B`.
- No sequence table and no special character names in the button code.

**Reset:** $C06C clears RAM. No Reset counter.

### Not covered

Secrets that do not depend on buttons.
