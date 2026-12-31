# Star Trek - 25th Anniversary (U)

Star Trek - 25th Anniversary (USA).nes

- MD5: 5d8a1695a502ad7cf31dc39d7775e49d
- SHA1: 26866222c9131a761fc4b8338877332388b09aa0
- SHA256: 4732c71c4f264af2559e8bcc098689f208f5ca8de8578ab1c286f4e600bf6625

## Secrets

### The name PHIL fills the screen

Probably the signature of a programmer. It has no other use.

1. Beam down to the planet **Garthos**, **Ibex** or **Temoku**. You land in a grey, rocky place.
2. Stand on one exact spot. The first character must be there. Where it is on the screen was not worked out; only its numbers are known (see the technical details).
3. Press **A, B, Up, Down, Left** and **Right**, in any order, without leaving the spot. Something must block your way there.
4. The whole room turns into the letters P H I L, which grow and shrink.

Partly confirmed in the emulator: the six buttons bring the letters, but the test of the exact spot was switched off there by hand, and the room was reached by a change in the game's memory. The three planets come from reading the game's code.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C00F, RESET $FF72, IRQ $C367

Status: **from code; the hidden screen was run in MesenCE.**

Pad routines: bank 15 $C323 (held $18) for the landing parties, bank 4 $AB63 (held $56) for the ship and menus. Both repeat until two readings agree.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: the name PHIL fills the screen

**In room $33 (a grey, rocky place), stand on one exact spot and press A, B, Up, Down, Left and Right, in any order.** The whole room turns into the
letters **P H I L**, which grow and shrink. It looks like a programmer's signature. It has no other use.

Bank 0 $855E runs every frame in that room. It does this:

- It checks that the first character stands at exactly `$0512` = $23 and `$051E` = $4E.
- While they stand there, it adds every button pressed to `$F8`. Stepping away clears it, so the four directions only count while something blocks the way.
- When all six have been pressed (`$F8` = $CF), it switches the four background picture banks between $78 and $7A in a loop. Those banks hold the letters.

The room is entry 7 of the list at bank 0 $810D. The room tables at $D0E4 and $D11C lead there only from room number `$B9` = $33.

**How to get there:** beam down to the planet **Garthos**, **Ibex** or **Temoku**. No mission is needed for it: room $33 is simply where you land on
these three. The table at bank 2 $9CA3 gives the landing room for each planet (`$0508`), and planets 0, 11 and 12 have $33. Their names
are at bank 12 $A90F. This is from code only.

Seen in MesenCE: I changed the first landing so that it leads to room $33, and switched off the check of the position in the emulator's memory. With all six
buttons the letters appear. With B left out they do not. The exact spot itself was not tried.

### Password

The password (bank 14 $A6BF-$A777) is 12 characters of 5 bits each. The first byte unscrambles the rest and must also equal their sum. A password that is all zeros inside is refused. No special word is tested.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 14 $A5A2-$A6BD | D-pad, A, B, Start | password entry |
| bank 14 $8F93-$9A8D | any | skips the story screens |
| bank 13 $89CD-$8B55 | D-pad, A, B, Start | flying and shooting |
| bank 6 $A5B8 | D-pad, A, B | menus on the planets |
