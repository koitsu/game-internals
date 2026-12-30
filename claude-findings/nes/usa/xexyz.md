# Xexyz (U)

Xexyz (USA).nes

- MD5: 77531b2aa5b6aa94180f42929b2f4799
- SHA1: 3437bf3bd23722ea7efbd01aafedd0df1e9b4e51
- SHA256: de46026bfad73cce28fdc5055adaad762d926fb05e864ade6bc458e86747c043

## Secrets

### Special passwords

Enter one of these on the password screen:

| Password | What you get |
|---|---|
| **E3D3D3D3DF** | starts in the last stage with weapon 5 at level 2 |
| **A2A4A6A8A0** | only the flying stages, one after the other |
| **BBA1357912** | only the other stages, with weapon 5 at level 2. It begins at a boss and is probably a tour of the bosses |

You start with 50 in money.

Confirmed: all three were tried in the emulator. What comes after the first stage of each was mostly not played.

### Full power in the flying stages

1. Right when a flying stage starts, hold **Select**.
2. Press **Up, Down, Right, Left**, and no other direction. You have only about one and a half seconds.
3. Your ship starts with both of its power levels at the maximum. It looks different.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $815A, RESET $FFD0, IRQ $FFD8

Status: **from code; the three passwords and the Select code were run in MesenCE.**

Pad routine: $81D1. Held $2D/$2E.
Bits: A 01, B 02, Select 04, Start 08, Up 10, Down 20, Left 40, Right 80.

### Secret: full power in the flying stages

Right when a flying stage starts, hold **Select** and press **Up, Down, Right, Left**. Your ship starts with both of its power levels at 4, the maximum.

- You have only about a second and a half: the game counts 96 steps ($0497 = $60).
- Press exactly these four directions. With five or more, the code does not count.
- The code is bank 4 $8DD8, with the list at $8E3D. It sets $0555 and $0556, which normally go up one at a time with items (bank 3 $88E8).

Seen in MesenCE, in the flying stage of password A2A4A6A8A0: $0555 and $0556 are 4, and the ship looks different. Without the code both are 0.

### Secret: three special passwords

The password screen compares what you enter with a short list (bank 0 $BADE) before it decodes it as a normal password.

| Password | Effect |
|---|---|
| **E3D3D3D3DF** | starts in the last stage with weapon 5 at level 2 |
| **A2A4A6A8A0** | plays only the flying stages, one after the other |
| **BBA1357912** | plays only the other stages, starting at a late area, with weapon 5 at level 2 |

All three start with 50 in the money counter $055C.

- The number of the matching password goes to $39. Bank 2 $A3A4 and $A4B4 use it to skip every second stage. Flying stages are the odd ones ($A281).
- For the third password the game also takes a shorter way into each stage ($A2BB). It looks like a tour of the bosses, and in MesenCE it did
  start directly at a boss, a large red armoured creature. The bosses after it were not seen.
- Also seen in MesenCE: the first password starts at a boss ship with 50 money and goes on to the card AREA 12-4; the second
  starts a flying stage.

A fourth entry in the list contains values that the password screen cannot produce, so it cannot be used. It would start in the last stage too.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 0 $89CB | Start, Select, Up, Down | title |
| bank 0 $B9F4 | Left, Right, A, B, Start | password entry |
| bank 0 $BD77 | Start | leaves the password display |
| bank 5 $854F | D-pad | shop and inn menus |

Bank 5 $B38B is a recorder for demo buttons. I found no call to it.
