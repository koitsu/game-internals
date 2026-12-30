# Gargoyle's Quest II - The Demon Darkness (U)

Gargoyle's Quest II (USA).nes

- MD5: 605d010f9e50c5336042377c44f9a342
- SHA1: d8c3c56dd45fd9c6b944b079b6ae366e4b6fc4bc
- SHA256: f03681ec846e861daf6420aca513bcbeeda69f90c135273e775e2bf1bbc80210

## Secrets

### Master password

You start at the beginning of the game with 9 lives in reserve instead of 2 and with all five powers (FIRE, BUSTER, TORNADO, CLAW and DARKFIRE).

1. On the start menu choose password.
2. Enter **1414 2135 1732 050**. **Up** and **Down** change a digit, **Left** and **Right** move.
3. Press **A**.

Confirmed: tried in the emulator.

## Technical details

Mapper 4 (MMC3), PRG 8x16K, CHR 16x8K. NMI `$C000`, RESET `$FDD0`, IRQ `$C144`.

Status: **from code; the master password was run in MesenCE.**

Pad routine `$C1F4`: held `$16` (pad 1) / `$17` (pad 2), new `$14` / `$15`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: master password

Choose password on the start menu and enter:

**1414 2135 1732 050**

(all 15 digits, left to right: `141421351732050`)

- Up/Down change a digit, Left/Right move, and A confirms.
- Bank 3 `$8E88`-`$8E9F` compares the entry with the fixed digits at `$8F55` before the normal password check, so it does
  not need a valid checksum.
- The digits are the square roots of 2 and 3: 1.4142135 and 1.732050.

What it gives, starting from the beginning of the game (`$058E` = 0):

- `$39` = 9: **9 lives in reserve**, the maximum, shown as MAELSTROM 9 on the LEVEL screen. A normal game starts with 2. (`$E484` takes one away at each death.)
- `$64` = `$1F`: **all five selectable powers**. A normal game starts with only the first (`$E294`). The game normally
  sets the other four bits one at a time (`$8B73`, `$8B7A`, `$893C`, `$89C3`), and the select menu at `$B989` checks them.
  Their names in the game's text table (bank 3 `$929C`/`$9344`, entries `$15`-`$19`) are **FIRE, BUSTER, TORNADO, CLAW and DARKFIRE**.

Seen in MesenCE: the password is accepted, `$39` and `$64` get these values, and the game starts at the King's introduction.
Only FIRE, the power in use, was seen on screen; the other four names come from the text table.

### Normal passwords

15 digits in shuffled order (table `$90F7`), scrambled by one digit, with two check digits (`$8EA1`-`$8F52`). They store
progress, powers and upgrades. Decoder at `$9106`.

### Other checks

| Where | What |
|---|---|
| `$B04C`, `$B0A1` | Start skips the intro and title |
| `$E30B` | Start opens the menu |
| `$E588` | A skips the wait on the game over screen |
| Bank 6 `$806A`-`$849F` | Normal play |

Controller 2 is read, but no code uses it.

### Reset

RAM is always cleared, so there is no Reset trick.
