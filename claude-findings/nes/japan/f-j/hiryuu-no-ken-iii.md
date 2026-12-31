# Hiryuu no Ken III - 5 Nin no Ryuu Senshi (J)

Hiryuu no Ken III - 5 Nin no Dragon (Japan).nes

- MD5: 15d5e8c43297ad609cad5a79a4b44d6f
- SHA1: cd30fcc912a1ef12379cd0464418f6dc529824db
- SHA256: d151c36729cc36be4c0cd43736c3147344a6967d7592917df7c15ba200fb5df8

## Secrets

### Everything at maximum

All energy goes to the maximum and no longer goes down, and all items and skills seem to be filled.

1. Get into a fight with commands (attack, magic, flee ...). These are the fights against big monsters shown from the front, not the ones where you punch and kick yourself.
2. While the command menu is open, hold **A + Select + Start**. It works in your own turn and in the enemy's turn.

In the test your energy went from 60 to 240, and the next attack did 255 damage instead of 20.

Confirmed: tried in the emulator. (The first fight was changed there into one of these fights.)

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F12D, RESET $E6A5, IRQ $F03F.

Status: **from code; the code was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $F977. `$67` new, `$65` held.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: everything at maximum

**In a fight with commands (attack, magic, flee ...), hold A+Select+Start while the command menu is open** (bank 7 $E1B1, called from the menu routine at bank 1 $BCB4).

`$9C` becomes 1:

- all energy values (`$A8`-`$AF`) go to the maximum
- `$C0`-`$CF` and `$D0`-`$DF`, which look like items and skills, are all filled
- energy no longer goes down (bank 1 $B110, $B12A)

It works in both menus of such a fight: your own turn ($A8F9: こうげき, ほうりき, ひりゅうのけん, なかま) and the enemy's turn ($A9C1: バリア, にげる, せいすい). These are the
fights against big monsters shown from the front, not the ones where you punch and kick yourself.

Seen in MesenCE: `$9C` becomes 1 and the energy `$A8` goes from 60 to 240. The next attack does 255 damage; without the code it did 20. To get to such a fight at once, I
changed one byte of the program in the emulator's memory, so that the first fight of the story became one of these.

### Other checks

| Where | What it does |
|---|---|
| Bank 1 $8125 | While `$0427` is not 0: hold Select+Start and press A to pause |
