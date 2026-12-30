# Crystalis (U)

Crystalis (USA).nes

- MD5: 7f305a2c8e55806c29bf7ceb036e83bd
- SHA1: c9144b473ac2a3b9bf3ea8054aff565460e5b2d4
- SHA256: 9bec6e35d1174f43a32c2db2be972a1627d04f3613ebb4246add2c2b4be0747f

## Secrets

### Warp to other places

1. During play hold exactly **A + B** on controller 1.
2. Press **A** on controller 2. Each press takes you to the next of 16 places:

| Press | What it looks like |
|---|---|
| 1 | first town, with an inn |
| 2 | sandy valley with trees |
| 3 | brown cave passage |
| 4 | cave mouth in the mountains |
| 5 | poison swamp, which takes your life quickly |
| 6 | snowy mountain pass |
| 7 | cave mouth above a green clearing |
| 8 | yellow-green mountain valley |
| 9 | on a boat on the water |
| 10 | cave with water or a waterfall |
| 11 | town with shop fronts and a well |
| 12 | green mountain valley |
| 13 | purple and brown mountain pass |
| 14 | desert with palm trees |
| 15 | brick room with two statues |
| 16 | cave mouth in the desert |

Confirmed: tried in the emulator.

### Freeze the game

1. During play press **B** on controller 2. The game stops.
2. Press **B** on controller 2 again to go on.

Confirmed: tried in the emulator.

### Leftover

A cheat for all items and level 15 is still in the game, but it is switched off here. It works only in the Japanese version.

## Technical details

Mapper 4 (MMC3), PRG 16x16K, CHR 16x8K. NMI `$F3B6`, RESET `$F2A4`, IRQ `$F443`.

Status: **from code; both secrets and the switched-off cheat were run in MesenCE.**

Pad routines `$FE80` and `$FEE0` (menus, with repeat): held `$43` (pad 1) / `$44` (pad 2), new `$4B` / `$4C`,
new with repeat `$4D` / `$4E`. A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: warp between areas (controller 2 needed)

During normal play, **hold A+B on controller 1 (nothing else) and press A on controller 2**.

Bank 15 `$CBC1`-`$CBEB`, reached from the main play loop (`$CB62` -> `$CB84` -> `$CB94` -> `$CBB4`) whenever Start and
Select are not pressed. No flag guards it.

- `$43` must equal `$C0` exactly, and `$4C` must contain A.
- `$6C` (map number) is loaded from the table at `$CBEC`, indexed by `$0780` & 15; `$0780` then goes up by one, so
  each press goes to the next of 16 places. `$6D` (entrance) = 0 and `$41` = 1 (load the map).
- Maps, in order: 02, 03, 04, 14, 1A, 20, 40, 42, 60, 64, 72, 78, 7C, 90, A8, 98.

Seen in MesenCE: all 16 warps load, and the game stays in normal play after each. The test kept the life counter `$03C1`
topped up, because the swamp (1A) killed a new character. The descriptions are from screenshots, not official names:

| Press | Map | What it looks like |
|---|---|---|
| 1 | 02 | first town, with an inn |
| 2 | 03 | sandy valley with trees |
| 3 | 04 | brown cave passage |
| 4 | 14 | cave mouth in the mountains |
| 5 | 1A | poison swamp, drains life |
| 6 | 20 | snowy mountain pass |
| 7 | 40 | cave mouth above a green clearing |
| 8 | 42 | yellow-green mountain valley |
| 9 | 60 | on a boat on the water |
| 10 | 64 | cave with water or a waterfall |
| 11 | 72 | town with shop fronts and a well |
| 12 | 78 | green mountain valley |
| 13 | 7C | purple and brown mountain pass |
| 14 | 90 | desert with palm trees |
| 15 | A8 | brick room with two statues |
| 16 | 98 | cave mouth in the desert |

### Secret 2: freeze the game (controller 2 needed)

During normal play, **press B on controller 2**. The game stops in a loop at `$CBFC` until B on controller 2 is pressed
again. This is a leftover developer pause.

Seen in MesenCE: after B the hero no longer moves while Down is held; after the second B he does.

### Switched-off cheat

- Holding exactly A+B on controller 1 at power-on sets `$0F` = 1 (`$F38D`). It must be a cold start: RAM `$0182`-`$0184`
  must not already hold "USO".
- The only code that reads `$0F` is bank 7 `$BF47`. On the status screen it would let controller 2 fill the empty item
  slots, set level 15 and money FFFF (any direction), or make the hero walk much faster (A sets the speed
  `$0340`/`$0341` to 9; seen in the Japanese version, where this cheat works).
- The status screen calls `$BF46`, which is an `rts` one byte before that code, and nothing else calls `$BF47`.
  **So the power-on hold does nothing in this ROM.**
- Seen in MesenCE with the `rts` changed to a `nop` in the emulator's memory and `$0F` = 1 set by hand: on the status screen, controller 2 Right gives
  level 15, and A sets the speed bytes to 9. The items and the money were not checked.

### Other checks

| Where | What |
|---|---|
| Title, name entry, save screens | normal menus |
| Status and item screens | normal menus |

### Reset

`$F35F` looks for "USO" in RAM. If it is there, Reset skips the opening logo. There is no Reset trick.
