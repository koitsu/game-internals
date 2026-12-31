# Adventure Island II (U)

Adventure Island II (USA).nes

- MD5: c55034ca190c9ba87b9a4a9cb9f3284d
- SHA1: bd2c9b3023759d09f3c4a97f7ca4886a2f41b926
- SHA256: 7f37e676473a3fd46b20a993f0e0b14709a5b4827293c69424226d90cd26b9de

## Secrets

### Choose the island

1. On the title screen wait until START/CONTINUE is shown.
2. Press **Right, Left, Right, Left, A, B, A, B** on controller 1. These must be the first eight buttons you press.
3. The list WORLD SELECT MODE appears. **Up** and **Down** move, **A** starts on that island.

After a wrong button wait until the title screen comes again. After a game over on the second island or later, press **Reset** first, otherwise the code does not work.

Confirmed: tried in the emulator.

### Keep your items when you continue

First you need a prize from one secret room. It is in one stage of **Fern Island**, the first island. That stage is a cave with blue walls. You can miss it, because the way over the island depends on the exits you take.

**Get the prize:**

1. Go to the late part of the cave. The hidden entrance is on the ground, just after a step down.
2. Jump about there until a key pops out. (Throwing a weapon at the place makes a sound.)
3. Touch the key. The room opens: "WELCOME TO MY SECRET ROOM. I'LL GIVE YOU THIS ITEM!" You can use it only once.

**Use it:**

1. After a game over choose CONTINUE on the title screen.
2. Hold any **direction** and press **Start**. You keep all your stored items.

It works until you choose START, press Reset or switch off.

Confirmed: both parts were tried in the emulator. (The place on the map and the game over were set there by hand.)

### Leftover

Several test menus of the developers are still in the game, but no way to open them was found.

## Technical details

Mapper 4 (MMC3), PRG 16x8K, CHR 16x8K. Fixed banks 14/15 at $C000/$E000.
NMI $E0CE, RESET $FFAE -> $E010, IRQ $E152.

Status: **from code; the world select was run in MesenCE, the secret room and keeping the items were run with the map position set by hand.**

Bank numbers below are 8K banks (`work/advisl2_8k`). Banks 10 and 11 run at $A000.

Pad routine $E1A6 (bank 15): new `$65`/`$66` (pads 1/2), held `$67`/`$68`, reads D0 and D1.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Main state is `$70` (mode) and `$71` (step). `$D0` = world.

### Secret 1: world select code

On the title screen, once START/CONTINUE is showing, press on pad 1:

**Right, Left, Right, Left, A, B, A, B**

A list of the eight islands appears. **Up/Down** moves, **A** starts on that island.

- $B195 (bank 10) stores every non-zero `$65` in `$0320-$0327`, count `$DF`, then compares
  all eight with the table at $A79E: `01 02 01 02 80 40 80 40`.
- A match sets `$70`=$0B, `$71`=$0A ($AA53) -> $B76F-$B7E1 (bank 11), the list.
- $B814: `$D0` = cursor + 1, then on to that world.

Limits:

- Only the **first eight** presses count. After a wrong one nothing more is recorded until
  the title is set up again (`$DF` is cleared at $AA0C). Select is recorded too.
- The check only runs while `$D0` < 2 ($AA48). `$D0` is 1 on a fresh title. After a game over
  in world 2 or later the title keeps `$D0`, so the code is ignored until Reset.
- The title gives way to the demo about 8 seconds after its music ends ($AA23-$AA3E).

Seen in MesenCE: the list is headed WORLD SELECT MODE. Two presses of Down and A start on Desert Island (`$D0` = 3).

### Secret 2: keep your items when continuing

On the title after a game over, choose CONTINUE and press **Start while holding any
direction**. The stored items are kept instead of being wiped.

It must be enabled first, by a prize in one secret room:

- $AAE5 (bank 10): CONTINUE + Start. If `$67` & $0F is zero **or** `$03D0` is zero, $AB04 clears
  the five item counts `$07C8-$07CC`. Otherwise they are kept.
- `$03D0` is set in one place only: prize 9 of the "WELCOME TO MY SECRET ROOM" room
  ($B338, bank 11).
- Prize 9 is given when the room was entered from scene `$20` and `$03D0` is still 0 ($B388).
- **Scene `$20` is on Fern Island** (world 1). $B290 copies a 32-entry table of scene numbers for
  the island into `$03E0`; the tables are listed at $A42E. `$20` occurs in only one of the eight:
  Fern Island's ($A43E), map position `$12`.
- The entrance is a hidden object, type `$84`, in that scene's object list (bank 8, table at
  $8020), at X = 2480, Y = 160 pixels. Six other scenes have a type `$84` entrance (Lake, Desert,
  Ice, Cave, Cloud, Volcano), but those rooms never give prize 9.
- On the Fern Island map the stage sits at (120,168) pixels; the starting stage is at (72,190)
  and the boss stage at (190,124) (coordinates at $A54E).
- The object is invisible at first. A thrown weapon that hits it makes a sound and vanishes
  ($DE25). Touching it makes it pop out ($879E, bank 12); touching it again enters the room ($98ED).
- The route between stages depends on which exit is taken ($B67A), so this stage can be missed.
- The room can be used only once: `$07DF` is set when you enter ($B181), and then the entrance removes itself (bank 12 $870C).
- `$03D0` is cleared when START is chosen ($AAD2) and at power-on or Reset ($A845).

Seen in MesenCE: with the map position set to $12 by hand the game loads scene `$20`, a cave with blue walls. The entrance is on the ground
just after a step down, late in the cave. Jumping about there makes it pop out as a key; touching the key opens the room: "WELCOME TO MY SECRET
ROOM. I'LL GIVE YOU THIS ITEM!", and `$03D0` becomes 1. For the walk, hits were switched off and the energy kept full in memory.

The effect was then checked with two of each item: after a game over (deaths forced in memory), CONTINUE with Start and Right held keeps
all ten items. Without a direction, or without the prize, all are lost.

### Unused: developer menus

Complete debug screens are still in bank 11, with their text in bank 7 ($87FC onwards):

| Screen | Code | Contents |
|---|---|---|
| SCENE SELECT MODE | $B4A3 | SCENE NO, DEBUG FL |
| WORLD SELECT MODE | $B5AA | WORLD NO, DEBUG FL |
| TEST MODE | $B8D1 | OBJ, CHA, SOUND, ENDING, STAFF, WARP, ITEM |

**No way in was found.** The entries that set `$70`=$0B with step 0 or 5 ($AA6C, $AA75) have
no callers. The other route, $BCA2, needs `$FF` non-zero, and only the scene menu sets it.
TEST MODE is reached only by Select from the other two.

The debug flag `$F8` is only set by those menus, so these button checks never act:

- $F4BB: Select freezes the game, pad 2 A steps it one frame.
- $F5BA: while paused, pad 2 A toggles a palette editor ($AA01, bank 13).
- $F472, $F494: bit 0 of `$F8` skips the death checks.

Pad 2 B ($AA7B, bank 13), which cycles the player's form, sits behind the call at $F4D9 on the
same path: `$F8` = 0 branches past it at $F4B9.

### Reset

$E010 clears $0000-$06FF. `$07F0-$07FF` holds a 00..0F signature; if it is wrong,
$0700-$07EF is filled with $FF. Reset presses are not counted and no button is read.

### Other button use

Pause ($F575), skip on intro and map screens ($B390, $B56F, $BD57), item choice before a stage
($B8ED-$B94A), "skip this island?" prompt ($B0C7), and normal player control (bank 13).

### Not covered

Hidden eggs, warp rooms and other gameplay secrets.
