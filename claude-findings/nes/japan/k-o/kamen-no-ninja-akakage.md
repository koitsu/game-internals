# Kamen no Ninja - Akakage (J)

Kamen no Ninja - Akakage (Japan).nes

- MD5: 9971d7c2cc6fc1cfc2c8b8a068268e6e
- SHA1: 2d9b39b264da4ac86438dcd78d8d002678cf577a
- SHA256: 2e9a1d7de3beeb9f62d1877908a643c239f3d27e93a543c3910dd2e78ed27abf

## Secrets

### The hidden helper

A man called Tomizou hides in the first parts of the game. Nothing on the screen shows where. If you find him, he speaks to you and gives you something.

Stand on the ground at the right distance from the start of the part and press **Up**. The place is about 36 points wide, so press Up every two steps or so. It does not work while you jump.

| Part | Distance from the start | When | What you get |
|---|---|---|---|
| 1 (the town) | 4 and a quarter screens | second time only | a piece of a scroll with a map, once |
| 1 | 6 and a third screens | always | 5 of the first thing in the lower row |
| 2 (the forest) | 4 and three quarter screens | always | another weapon |
| 2 | 8 and a quarter screens | always | 5 of the second and 5 of the third thing |
| 4 (the red forest) | 3 and two thirds screens | second time only | two weapons, one of them the sword Masamune |
| 4 | 4 and two thirds screens | always | 5 of the fourth and 5 of the fifth thing |
| 6 (the brown forest) | 1 and two thirds screens | second time only | only a hint |
| 6 | 2 and two thirds screens | always | the boomerang |

"Second time" means: after part 12 the game goes back to part 1.

The first time, parts 2 and 4 begin with an opponent, and the picture does not move on until he is beaten. Tomizou does not come before that.

In **part 3** (the village with the huts) he hides in the two wooden watchtowers, a little after 4 and 6 screens from the start. Jump up into the tower, so that you stand on its floor, and press **Down**. In the second tower you get mines. In the first tower he only tells you something, and only the second time.

Confirmed: tried in the emulator, all ten places. Seven of them were reached by walking there, the others by changing the position in the memory. In most tests the part was chosen by hand, and the hero could not be hurt. We describe the things by what the memory and the pictures show; the names in the game may be others.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C7B8, RESET $C000, IRQ $C905.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $CC94, read until two results are the same. Controller 1: `$02` held, `$04` new. Controller 2: `$03` and `$05`, not used in the game. `$0F` could mix in controller 2 ($CC5E), but nothing sets it.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The order of the bits was wrong here before; that is why the helper was missed.

### The helper

Bank 7 $DF0A, called from $C740 when the hero is on the ground (`$77` = 0) and the page with the weapons is closed (`$9C` = 0). It needs Up or Down (`and #$30`), `$8C`, `$0399`, `$70` and `$DE` must be 0, and the round `$E0` must not be 2. The position is `$CC`:`$CB` = `$2C`:`$2B` + `$61`.

For Up, the table at $E00E gives a list for the part `$E1`. An entry has 6 bytes: screen, position, round (0, 1 or 2 = both), two things, and the text (`$03BF`). In the ROM the screen is one lower than here in all lists but the first; $DF64 adds 1. The position may be 18 lower to 17 higher.

| `$E1` | Screen, position | Round | Things | Text |
|---|---|---|---|---|
| 0 | 4, $40 | 1 | 7 | $0D |
| 0 | 6, $58 | both | 0 | $07 |
| 1 | 4, $B8 | both | $0C | $0A |
| 1 | 8, $38 | both | 2 and 1 | $09 |
| 3 | 3, $A8 | 1 | $0A | $10 |
| 3 | 4, $A8 | both | 4 and 3 | $0B |
| 5 | 1, $B0 | 1 | none | $0F |
| 5 | 2, $B0 | both | $0E | $0C |

Things 0 to 4 set `$03A5,x` = 5. Thing 7 adds 1 to the pieces of the scroll `$03AC`, once (`$03B1`). Thing $0A sets `$03A0` and `$03A1` = 2, and the higher ones set `$03A0` + (number - $0A) = 2.

For Down in `$E1` = 2 ($DFE2), the ground under the hero (`$037A`) must be $8D. Only the floor of the watchtowers has this number (bank 5, part of the map $5C; at screens 4 and 6, position $50 to $6F). Screen 4 works only in round 1 (text $0E). Otherwise `$03A3` = $FF and text 8.

Seen in MesenCE (1 January 2027): every entry of the table gave its text and its things, for example `$03A5` = 5, `$03A0` and `$03A1` = 2, `$03AC` = 1, and `$03A3` = $FF. Walking there and pressing Up, or Down in both towers, was done for the second place of part 1, the first ones of parts 1, 2 and 4, the second one of part 6, and the two towers. The hero was made safe from harm for that. The opponent of part 2 (`$0399` = $FF) was removed with the switched-off test at $C945, and then the place at screen 4 worked the first time through as well. Controls: the place at screen 4 of part 1 in round 0 gave nothing, and neither did the first tower; Up at other places did nothing.

### Switched off

Four tests of buttons were left in the program, but with `and #$00`, so they never work:

- Bank 7 $C066: would set `$037E`, after which the hero loses no energy (bank 3 $BB9E).
- $C071: would give all weapons at the start.
- $C5CC, asked from $C5F6, $C637 and $C682: would go to the next part at once.
- $C945 (controller 2): would end the fight with the opponent at the start of a part (`$0399` = 0).

The other uses are ordinary: Start on the title and in the game, Select on the title ($FA5D), the page with the weapons ($C28D to $C419), and walking, jumping and fighting. Reset looks at no buttons.
