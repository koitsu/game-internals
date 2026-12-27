# The Battle of Olympus (U)

Battle of Olympus, The (USA).nes

- MD5: 70154f4853e073acbffcf9f23c9b4042
- SHA1: 1b1b4d1e0a67822c9f623f9d3888b5df13c9128f
- SHA256: 83a5680115230b39d3695e65da921af9134757dddc263e7dc0aeeafa0ee6fee1

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

There is no list of special passwords in the password check, and no special names were found.

## Technical details

Mapper 1, PRG 8x16K, CHR RAM. NMI $D430, RESET $FFDA (-> $C002), IRQ $FFDA. Last bank fixed at $C000.

Status: **from code, not yet run.**

### Result: no secret codes found

Pad routine $D7B8 (bank 7): pad 1 only (standard + expansion bit). New `$F8`, held `$F9`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

| Address | Check | Use |
|---|---|---|
| $C0BE | Start / Select | in play: item screen / use item ($E449) |
| $C649-$C6C0, $CA14, bank 0 $8771, $A5F5 | A, B, directions | play |
| $DC75, $DCFC, $E12C | A, B, Left, Right | text, yes/no answers, item screen |
| $E9E6, $EB3D | all | password and name entry |
| $EBFB, $EDF6 | Start; Up, Down | title menu, map screen |

No code compares input with a stored sequence, counts presses, or tests an unusual button combination.

### Password and names

The password check ($E022) is purely mathematical: two checksums over 26 symbols of 6 bits each, then 22 game
values are unpacked into `$DF-$F4`. There is no list of special passwords.
The names typed at the start are stored in `$E3-$EE`; no code that compares them with anything was found.

Not examined: whether a made-up password with valid checksums could give values the game never saves itself.

### Reset

$C002 clears RAM ($D31D). There is no warm-boot signature, so pressing Reset has no hidden effect.
