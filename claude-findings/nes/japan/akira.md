# Akira (J)

Akira (Japan).nes

- MD5: b7ce9fcb26417a4ff21ab33190b21554
- SHA1: 2cdc14905a880140c8fa69be9ac5937482b73bc7
- SHA256: 260be27c2d7a5f1669e46a8c95a6fb01974c82451aef6fdfe2f9a1ba697bc662

## Secrets

### Get a password with controller 2

1. Play until a menu with choices is open, such as はなす (talk) and みる (look).
2. Press **A** on **controller 2**.
3. ミヤコ (Miyako) asks if you want to stop. Press **A** on controller 1 for yes or **B** for no.
4. After yes you get a password. Then the game goes back to the title, where CONTINUE takes the password.

Confirmed in the emulator. This is probably the normal way to stop, and the manual may explain it.

### Other secrets

No secret button code was found in the parts of the code that check the buttons.

## Technical details

Mapper 33, 8x16K PRG, 32x8K CHR. NMI $C146, RESET $C000, IRQ $C1A2.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $CFA5. held `$32`/`$34`, new `$33`/`$35`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. Nearly all of the 120 tests are A or B in menus.
Controller 2 is tested twice:

- A at $D6B7, called through $FE57 while a menu with choices is open: puts $17 in `$52` (the number of the scene) and $10 in `$54`. Scene $17 is the one with the password.
- B at $CF35: goes to the next scene (`$52` + 1). No call to $CF2F, where this piece starts, was found, so it looks like a leftover.

Seen in MesenCE (26 December 2026): at the first menu (`$52` = 1) A on controller 2 made `$52` = $17 and Miyako appeared; A on controller 1 then gave a password and the title came back. B on controller 2 did nothing. While only text was on the screen, controller 2 did nothing.

### Reset

No reset trick.
