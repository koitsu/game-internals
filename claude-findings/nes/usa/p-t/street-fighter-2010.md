# Street Fighter 2010 - The Final Fight (U)

Street Fighter 2010 - The Final Fight (USA).nes

- MD5: 7b96bd82a741ff571b3d95909ebe616b
- SHA1: 255ebb2d7c57ac52fdf2b9476df0ab3af6ed2113
- SHA256: 019237819365bd9ddd8e1f7b25a1df9777e97d334beb64f60592c06e1c5bb89a

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, PRG 8 x 16K, CHR 16 x 8K.

Status: **from code, not yet run.**

Pad routine bank 7 $C17E, called from $C04B. Held: `$10`/`$11`. Newly pressed: `$12`/`$13`.
Bits are in the opposite order from most games: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no joypad or Reset secret found

No sequence table, no press counter, and no hidden held-button combination in the menus.

- Pad 2 is read, but nothing ever uses it.
- The stage number `$AB` is changed only by normal progress. No menu writes to it.
- Held directions combined with A or B are used only for ordinary moves (shots in different directions, jumps, climbing).

### Reset

$FF80 clears all RAM. Nothing survives, so Reset is the same as power-on.
Choosing to quit on the continue screen also jumps here.

### Button consumers

| Address | Use |
|---|---|
| bank 5 $9BE6, $9BF4, $9C2B | Start skips the opening logo, title and story |
| bank 5 $A2C9 | Start skips a story scene |
| bank 5 $AB1F-$AB66 | continue screen: Up, Down, Select choose; A or Start confirms |
| bank 6 $8080 | pause |
| bank 6 $82D1-$8987, $8C98-$8F09 | player control |
| bank 7 $D992-$DA1D | player movement |

$81A1, $CE8F and $CEAB write zero to the button bytes, to freeze the player during scripted scenes.
