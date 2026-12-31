# Legacy of the Wizard (U)

Legacy of the Wizard (USA).nes

- MD5: 32af9442b43a1359a2987bbf72486a9d
- SHA1: 2c24924cb03ba86ae891dda4318d1dde0ca90cd9
- SHA256: 079f648d669966357fe4414a986573eacd7ecadf5c4f289c288427b8c5f491f1

## Secrets

### Help mode

Your life is filled up again when you die, up to three times. You need two controllers.

1. On the title screen hold **all eight buttons at once**, shared between the two controllers. For example **A + B + Select + Start + Left + Up** on controller 1 and **Right + Down** on controller 2. A sound plays and the game starts.
2. Use the wings or the suit of armor when you have **no magic left**. A sound plays. The three rescues are now ready.
3. When you run out of life, it is filled up again. Press a direction to go on. This works 3 times, but not in the last fight.

Confirmed in the emulator: the code starts the help mode, step 2 makes the rescues ready, and the three rescues work. (The magic and the life were set to 0 there by hand.)

The Japanese version, [Dragon Slayer IV - Drasle Family](../../japan/a-e/dragon-slayer-iv-drasle-family.md), has the same help mode.

#### More in the help mode

- **Music:** in the family's house, put the hand on the lower right part of the small picture on the wall and press **A**. Each press plays the next of 16 pieces. Confirmed in the emulator.
- **Items, gold and keys:** while the rescues are ready, put the hand on the same spot and press **A + B + Left + Right** together, again shared between two controllers. You get 16 of each of 14 items, and as much gold and as many keys as you can carry. Confirmed in the emulator. (The rescues were switched on there by hand.)
- **Shop:** if you cannot pay for the round crystal, you get one suit of armor instead, and it costs nothing. Confirmed in the emulator. (The shop was opened there by hand.)

### Leftover

A code that shows the ending is still in the game, but it cannot be entered with normal NES controllers.

## Technical details

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $D1FE, RESET $FFE0.

Status: **from code; the help mode, the music spot, the 16 items, the rescues and the shop gift were run in MesenCE.**

Pad routine: $CC43. `$20` both controllers together, `$21` the second data line of the controller ports.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A normal D-pad cannot press Left and Right at the same time. The first code needs all four directions, but the game adds both
controllers together, so two controllers can share the buttons.

### Secret: help mode

On the title screen, have **all eight buttons held at once** ($AED0). For example, hold A + B + Select + Start + Left + Up on
controller 1 and Right + Down on controller 2. A sound plays, `$37` is set, and the game starts. Then:

| When | What happens |
|---|---|
| You use item 0 (the wings) or item 1 (the suit of armor) with no magic left ($D5A8) | a sound plays and `$37` changes from "on" to "3 rescues" |
| You then run out of life, except in the last fight ($B35A) | your life is filled up again instead; this works 3 times |
| You cannot pay for item 13 (the round crystal) in a shop ($E481) | you own one suit of armor (item 1) instead: its counter is set to 1 |
| You press A on the picture on the wall of the family's house ($E13F) | the next of 16 pieces of music plays |

There is one more step. While the rescues are active, stand on the music spot and press **A + B + Left + Right** together
($E168; again both controllers count). You get 16 of each of the 14 items, and as much gold and as many keys as you can carry.

Item numbers count from 0 in the order of the INVENTORY screen, left to right (`$60` to `$6D`): 0-7 are the upper row, 8-13 the first six of the lower row. The
screen shows pictures only, so the names here are my description of them. The crown and the sword at the end of the lower row are not among the 14.

Seen in MesenCE: with the buttons shared between two controllers `$37` is set and the game begins in the family's house.
A hand moves around that room. With the hand on
the lower right part of the small picture on the wall, each press of A plays the next piece (`$8E` goes up). With `$37` set by hand to "3 rescues",
A + B + Left + Right there fills the item counters I looked at (`$60`, `$61`, `$6D`) to 16, and the gold and keys go up too.

The rescues, also with `$37` set by hand, and the life set to 0 by hand each time: three times the life bar fills up again and the game goes on once you press a
direction; the fourth time it is GAME OVER. Without the help mode the first time is already GAME OVER.

30 December 2026: with item 0 in the hand and `$59` (magic) = 0 by hand, pressing B in front of the house changed `$37` from $1A to $FD, so step 2 works.

30 December 2026, the shop: the shop was opened by hand (the jump at $D43F changed in the emulator's memory to $E424) and sold item 13 for 10 gold (`$80` = $0D, `$81` = 10 by hand). Help mode and 5 gold (`$5A`): A gave `$61` = 1, and the gold stayed 5. Without the help mode `$61` stayed 0. With 32 gold the crystal was bought as usual (`$6D` = 1, 22 gold left) and `$61` stayed 0.

### Leftover: the ending, only for Famicom controllers

If `$21` is exactly A + Left + Right on the title screen ($AEDE), the game goes straight to the ending with the credits (bank 6 $B13D).
But $CC43 fills `$21` from bit 1 of $4016 and $4017. The Famicom uses that line for controllers in its expansion port. The normal NES
controllers use bit 0, so **they cannot enter this code**. An earlier version of this file said controller 2, which was wrong.

Seen in MesenCE: the three buttons on controller 2 do nothing. When I put the value into `$21` by hand, the credits came.

### Reset

The RAM is cleared. No button check and no Reset counter.
