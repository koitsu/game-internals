# Neunzehn - 19 (J) (disk)

Neunzehn - 19 (Japan).fds

- MD5: 3075aa99cf591cd5ed5366a30be5043a
- SHA1: b31c759efd870f189acccd8b18e8928c2b070519
- SHA256: 20e6488e72077438bb08f01da333e795182f1e7477daf19ded18ad39f3da2e8e

## Secrets

All three use controller 2.

### See an enemy base

Put the cursor of the map on a base of another country and press **A + B** together on controller 2. The window with its units opens, which the game normally shows only for your own.

Confirmed: tried in the emulator.

### See an enemy unit in battle

In a battle against the computer, when it is your turn:

1. Put the cursor on an enemy unit.
2. Hold **B** on controller 2.
3. Now press **A** on controller 2 too. Its data are shown.

The order matters: when A is already held on controller 2, A on controller 1 does nothing.

Confirmed: tried in the emulator.

### Play for the computer too

Hold **A + B + Down** on controller 2 while a battle is loading. Begin to hold them after you have moved your unit onto the enemy, not before, because controller 2 also moves things on the map. In that battle the enemy no longer moves by himself: you give the orders for both sides.

Confirmed in the emulator for the first turn of the enemy.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

`$1D` both controllers together, `$1E` controller 2 only. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code (file NEUNZEHN)

- $7FBC: on a base whose owner (`$6202`,x) is not `$656C`, `$1E` with both bits of $C0 opens the window ($8199) all the same.
- $9DE4: with `$656F` = 0 (no second player), `$1E` = $C0 looks for a unit of the other side at the cursor.
- $9188: `$1E` with the bits $C4 at the start of a battle sets `$6584`. At $9359 the turn of the other side then runs the player's routine $9CD8 instead of the computer's $A563.

- $AF4A: `$EE` = the buttons that are new in `$1D`, both controllers together. In battle ($9D60) `$EE` must be exactly 80, so A has to be the only new button.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): on the map the units of the mountain army (ロード, ガード) were listed with A + B on controller 2; with A alone nothing opened. For a battle an enemy unit was put next to the own one by hand (`$6216`, `$6217` = 2). With B held and then A on controller 2, $9DED ran and the window of the enemy unit opened; with A alone it did not. With A + B + Down held while the battle loaded, `$6584` was 1 and the first turn of the enemy ran $9CD8, not $A563; without them $A563 ran.
