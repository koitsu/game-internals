# Willow (U)

Willow (USA).nes

- MD5: 4941a24c61c16b2323dbce5b496a135c
- SHA1: 4df3205b69fe5dd3ed8d7db2cd65c00ac8a2dfbc
- SHA256: 49b92340fca6d5e3622c8eaba449207d1bdcb8fbcf75a46cf09dced247d7ef12

## Secrets

### Cheat passwords

Enter one of these passwords. Mind the capital and small letters. The I in the second one is a capital i.

| You start | Password |
|---|---|
| at level 1 | `5Dq Hg2 yN6` and `DqH g2z M7C` |
| at level 16 | `u3z M7C pIf` and `3zM 7Cq HK9` |

You start at the beginning of the story. During play you now have these cheats:

**All items and magic**

1. Press **B** on controller 2.
2. Open the menu and choose what you want to use. You also get a lot of experience.

**Walk through everything**

1. Hold **A** on controller 2 while you walk.

**Warp to other places**

1. Press **Select**. Two numbers appear.
2. Hold **A** and press **Up** or **Down** to change the first number. Hold **B** and press **Up** or **Down** to change the second.
3. Press **Select** again to go there.

Which numbers lead where was not written down.

Confirmed: tried in the emulator.

### Leftover

A code of 16 buttons for the same cheats is still in the game, but it does nothing.

## Technical details

Mapper 1, 8 x 16K PRG, bank 7 fixed at $C000. Status: **from code; the passwords, the warp, walking through everything and the item cheat were run in MesenCE.**
They were computed with a port of the game's own routine (`work/willow/password.py`).

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$27/$28` = held P1/P2, `$29/$2A` = newly pressed P1/P2.

### The button code that cannot be entered

Handler $ECD5, table $ECFC, 16 presses:

> **Up A Up A Down A Down A Left B Left B Right B Right B**

A wrong press locks it until Reset. Success sets event flag $4D (`$0609` bit 5), the cheat flag.
**Nothing calls $ECD5**: no jump, branch or pointer to it was found in any bank. The code is
left over and does nothing in this version. The cheat effects themselves are still active.

### Turning the cheat on with a password

Passwords save $0600-$0609 (table bank 6 $B91C), which includes the cheat flag. The only
checks are a 6-bit sum, a 6-bit xor and level < $10.

| Start | Password |
|---|---|
| New character (level value 0) | `5Dq Hg2 yN6` / `DqH g2z M7C` |
| Highest level (level value 15) | `u3z M7C pIf` / `3zM 7Cq HK9` |

Lowercase letters: q, g, y, z in the first password; u, z, p, f, q in the second. The I in the second is a capital i. Neither password
contains story progress.

Seen in MesenCE: both are accepted and set `$0609` to $20. The first starts at level 1 with MP 17 and HP 24, the second at level 16 with
MP 255 and HP 240. An earlier version of this file gave a wrong second password: it saved the level in 6 bits, but the game uses 8.

Password grid:

```
A B C D E   Z a b c d   0 1 2 3
F G H I J   e f g h i   4 5 6 7
K L M N O   j   k   l   8 9 ! ?
P Q R S T   m n o p q   u v w x
U V W X Y   r   s   t   y z <- ->
```

### What the cheat does

- **Map warp** ($801C): Select shows two hex numbers. A + Up/Down changes the first (`$42`),
  B + Up/Down the second (`$43`), Select again warps there.
- **Walk through everything** ($8212, $8245): hold **A on pad 2**.
- **All items and magic** (bank 6 $9D94): press **B on pad 2**. It also sets the top digit of the
  experience counter to 9.

Seen in MesenCE: Select shows the two numbers, and B on pad 2 changes the experience from 0 to 90000. After changing both numbers,
Select leads to another place. There the hero could not go up; with A held on pad 2 he walked straight on. 
After B on pad 2 the menu lists 8 swords, 8 shields, 12 magics and 15 items. The new character of the password starts with none;
nothing is equipped until you choose it.

### Unused code

- $EBC0: sprite viewer, no caller found.

### Not covered

Passwords other than the cheat flag, and secrets that do not depend on buttons.
