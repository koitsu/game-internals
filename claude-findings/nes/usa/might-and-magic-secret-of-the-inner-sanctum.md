# Might and Magic - Secret of the Inner Sanctum (U)

Might & Magic - Secret of the Inner Sanctum (USA).nes

- MD5: 4e179a18fc93d7e2f415494eca4ca34a
- SHA1: f03848e1ec1e5d77b958551d6be74fe3fed40a5f
- SHA256: 69975256290749f2d867f090d68cec3cc06c336ad102c8c738afa45ce7a69b44

## Secrets

### Erase the saved game

**Warning: this destroys the saved game on the cartridge.** Afterwards the game starts as if it were new.

1. On **controller 2** hold **A + B + Down** and switch the console on or press **Reset**. The screen stays black.
2. Keep holding **A + B** and let go of Down.
3. Still holding **A + B**, press **Up, Right, Up, Left**, one at a time.

With any wrong button nothing is erased and the game starts normally.

Confirmed: tried in the emulator.

### Leftover

Another test code of the developers does nothing any more.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR, battery RAM. NMI through RAM ($067E), RESET $FF70, IRQ $DB8D.

Status: **from code; the code was run in MesenCE with a real saved game.**

Pad routines: controller 1 at $E426 (`$0200`), controller 2 at $E3B9 (`$0202`), both held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: erase the saved game

**Warning: this destroys the save on the cartridge.** On controller 2:

1. Hold **A + B + Down** and switch the console on, or press Reset.
2. Keep holding A + B and let go of Down.
3. Still holding A + B, press **Up, Right, Up, Left**, one at a time.

If all four are right, one byte of the save's signature (`$6003`) is set to 0. The game then finds no saved party and starts as if the cartridge were new.

How it works: the reset code calls $EA24 before anything is shown. It compares controller 2 with $C4 (A + B + Down) and, if that matches, stays in a loop at
$EA48 on a black screen until the four steps `C8 C1 C8 C2` have been done. Only A + B ($C0) is allowed in between. Any other button ends the attempt and the
game starts normally.

Seen in MesenCE: I started a new game, named the hero and saved at the inn in Sorpigal. After a normal Reset the saved hero is there and play goes on.
After the code the hero is gone: the game welcomes you to Sorpigal and asks "What is your name?" again. `$6003` was $45 before and 0 after.

### Leftover: disabled test key

$E404 checks for **B + Down on controller 2 together with A on controller 1**, once play has begun. The call that followed has been overwritten with three `nop`, so
nothing happens now.

### Other checks

Controller 1 is used for the title menu (bank 5 $AFF7, $B033), the menus and lists ($D4B5, $D676, $EB6E, $EE75), movement ($CCAB) and
walking on after a message ($E3A5). None of these looks for a sequence.

### Reset

See the secret above. Nothing else is read there.
