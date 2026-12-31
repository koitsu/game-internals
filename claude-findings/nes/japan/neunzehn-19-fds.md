# Neunzehn - 19 (J) (disk)

Neunzehn - 19 (Japan).fds

- MD5: 3075aa99cf591cd5ed5366a30be5043a
- SHA1: b31c759efd870f189acccd8b18e8928c2b070519
- SHA256: 20e6488e72077438bb08f01da333e795182f1e7477daf19ded18ad39f3da2e8e

## Secrets

All three use controller 2.

### See an enemy base

Hold **A + B** on controller 2, put the cursor of the map on a base of another country and press **A** on controller 1. The window with its units opens, which the game normally shows only for your own.

Not tried yet: this comes from reading the game's code.

### See an enemy unit in battle

In a battle against the computer hold **A + B** (and nothing else) on controller 2 and press **A** on controller 1 on an enemy unit. Its data are shown.

Not tried yet: this comes from reading the game's code.

### Play for the computer too

Hold **A + B + Down** on controller 2 while a battle is loading. In that battle the enemy no longer moves by himself: you give the orders for both sides.

Not tried yet: this comes from reading the game's code.

## Technical details

Status: **read in the code.** Nothing was run. The game was only started in MesenCE.

`$1D` both controllers together, `$1E` controller 2 only. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code (file NEUNZEHN)

- $7FBC: on a base whose owner (`$6202`,x) is not `$656C`, `$1E` with both bits of $C0 opens the window ($8199) all the same.
- $9DE4: with `$656F` = 0 (no second player), `$1E` = $C0 looks for a unit of the other side at the cursor.
- $9188: `$1E` with the bits $C4 at the start of a battle sets `$6584`. At $9359 the turn of the other side then runs the player's routine $9CD8 instead of the computer's $A563.
