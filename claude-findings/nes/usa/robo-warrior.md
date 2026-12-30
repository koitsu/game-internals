# Robo Warrior (U)

Robo Warrior (USA).nes

- MD5: 46e1e7158ef6fb1fc52249067a840556
- SHA1: a224ae90d740ae9b0940257114f2fb4cba0b118d
- SHA256: e9c1febf2d832b133f013e9cadaffea5c5bd72a40a8a37bbdcd9ffd63c79053c

## Secrets

### Cheat mode

It gives you:

- **Unlimited bombs.**
- **Unlimited items**, even those you do not have.
- **Walking through walls**, see below.
- **Stage select**, see below.

You can still be hurt. The cheat mode stays on until you press Reset or switch off, even after a game over.

You need two controllers. The conditions are strict:

1. Get the Megaton bomb from the first idol room. Have **exactly 62 bombs**, full energy and **exactly 4 life pods**.
2. Stay in the stage until its music has played through at least once (about one minute). The dark stages 2-2, 4-2, 6-3 and 8-2 do not work, nor do boss stages and inner rooms.
3. Kill a **Lurcher** with the normal weapon. For the last shot you must face **down**. A Lurcher is a wide figure with a domed head and arms; it takes about 20 shots. Do not kill another kind of enemy after it.
4. Press **Select** and move the cursor to the Energy Tank (far left, second from the top). Do not use it yet.
5. Hold **Up + Left** on **controller 2**.
6. Press **A** twice on controller 1. The tank fills your energy at the right moment.

There is no sound or message. Try whether bombs are unlimited. A failed try does no harm. If you kill two Lurchers in a row, you get 10 bombs more; check your number again.

Confirmed by the user, and in the emulator with the conditions set by hand.

### Walk through walls (cheat mode only)

1. Press **Start** to pause.
2. Hold **Select + B**.
3. Press **Start** again, and keep Select + B held while you move.

This also reaches hidden rooms that you normally enter through the top of the screen.

Confirmed by the user and in the emulator.

### Stage select (cheat mode only)

1. During play hold **Up + Left**, then also press **Select**.
2. **A** goes to the next stage and **B** to the one before. "Period F", the last choice, is the ending.
3. Press **Start** to begin. You keep your items and bombs.

It does not work in the boss stages (3-3, 5-3, 6-4, 7-3, 7-5, 8-4, 8-5) or in inner rooms.

Confirmed by the user and in the emulator. (That the last choice is the ending comes from reading the game's code.)

### Leftover

A screen with the text of the theme song is still in the game, but it seems that it cannot be reached.

## Technical details

Mapper 2 (UxROM), 8 x 16K PRG, CHR-RAM. Addresses are in the fixed bank (bank 7) unless noted.
Status: **from code; the cheat mode, wall walking and the stage select were run in MesenCE, with the conditions set by hand, and were confirmed by the
user.** Joypad/Reset secrets only.

Buttons (`$CFBF-$CFF6`, in the NMI):
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

| Address | Meaning |
|---|---|
| `$0E` / `$10` | controller 1 held / newly pressed |
| `$0F` | controller 2 held, with Select and Start masked off (`AND #$CF`) |

Normal controls: D-pad moves, A shoots or uses the selected item, B lays a bomb, Select opens the
item screen, Start pauses. Controller 2 has no normal use at all.

### 1. Cheat mode: controller 2 Up+Left under exact conditions

`$C6B0-$C6E1`, run every frame of ordinary stage play. All of these must be true in the same frame:

| Check | Meaning |
|---|---|
| `$0528` = `05` | the last ordinary enemy destroyed was type 5 (see below) |
| `$01B9` != 0 | the stage music has played through once since it last started |
| `$0F` = `0A` | **controller 2 holds Up+Left**, no other D-pad/A/B (its Select/Start are ignored) |
| `$01C6`,`$01C7` = `FF 0F` | energy completely full (12 units) |
| `$78` = `02` | the player is facing **down** |
| `$4C` = `3E` | exactly **62 bombs** |

Then `$01ED` = 1. There is no sound or message.

There is no order and no penalty: a failed check does nothing, and it is tried again next frame.
Controller 2 can simply hold Up+Left while controller 1 sets up the rest.

Seen in MesenCE, with the other five conditions set in memory by hand: Up+Left on controller 2 sets `$01ED` to 1. Meeting the conditions by
playing was not tried in the emulator. The music flag `$01B9` was seen to become 1 by itself while standing still in a stage.

#### Steps (from the user)

1. Let the stage music loop at least once.
2. Have the Megaton bomb from the first idol room, exactly 62 bombs, full energy and exactly 4 life pods.
3. Kill a Lurcher (enemy type 5) with the normal weapon, facing **down** for the last shot.
4. Press Select, and move the cursor to the Energy Tank (far left, second from the top). Do not use it yet.
5. Hold **Up+Left on controller 2**, then press A twice on controller 1.

The Energy Tank fills the energy at the right moment. The full energy the code asks for is 12 units: the 4 life pods and the 8 parts of the bar. The code does not
check for the Megaton bomb or for the weapon used, so those two help you to meet the conditions, but are not conditions themselves.

How to meet the conditions:

- **Enemy type 5** is a three-tile-wide figure with a domed head and arms, and is one of the toughest:
  20 ordinary shots or one bomb (thresholds at bank 6 `$9310`). It can be generated in stages 1-1,
  2-2, 3-1, 3-2, 4-2, 4-3, 5-1, 5-2, 6-1, 6-3, 7-1, 7-2, 7-4, 8-1, 8-2 and 8-3, and in the opening
  stage's table (bank 6 `$A396`, `$A404`). Destroying another ordinary enemy (types 1-4, 6-8)
  afterwards spoils it. Starting a stage clears it (`$C276`).
- **Two type 5 in a row** give +10 bombs (bank 6 `$9854-$9877`), which changes the bomb count.
- **Music:** `$01B9` is set by a command in the first voice of song 1 (bytes `EE 01` at bank 5
  `$94C8`), 3456 frames (about 58 seconds) after the song starts. Starting any song clears it. The
  item screen does not restart the song; coming back from an inner room does. The dark stages
  (2-2, 4-2, 6-3, 8-2) use song 3, which has no such command, so the cheat cannot be entered there.
- **Energy** drains by itself, about one unit every 5 seconds (`$F205`), so it is full only for a few
  seconds after a full refill (e.g. the item handled at `$E59D`).

`$01ED` is cleared only by the power-on/Reset code (`$C125`). It survives death, game over, a new
game and the ending. It stays active in stages where it cannot be entered.

#### What cheat mode does

- **Unlimited bombs:** laying one costs nothing, and works even with 0 (`$E098`, `$E142`).
- **Unlimited items:** every item can be selected even with none in stock (`$E850`), and using one
  with A does not reduce the count (`$DDAA`).
- **Walk through walls:** hold **B+Select** on controller 1 while moving (`$CBDE-$CBF5`).
  Pressing Select opens the item screen, so: press Select and keep it held, press B to close the
  screen, then keep both held and move.
  Another way, from the user: Start (pause), hold Select+B, Start again, and keep Select+B held. This also reaches hidden rooms that are normally entered through
  the top of the screen.
- **Stage select:** see 2.
- Not invincible: nothing in the damage or energy code reads `$01ED`.

### 2. Stage select (cheat mode only)

During ordinary stage play, hold **Up+Left+Select** on controller 1 (`$C387-$C396`, exact compare
`$0E` = `2A`; not while dying). Hold Up+Left, then press Select. The check comes before the
item-screen check, so the item screen does not open.

A screen shows the stage name (bank 6 `$AA15-$AA5C`):

- **A** = next stage, **B** = previous, no wrap (`$4A` = `00` to `1B`)
- **Start** = begin the chosen stage from its start; items and bombs are kept (`$C3DC` -> `$C1F4`)
- Values: `00` opening stage, `01`-`1A` stages 1-1 to 8-5, `1B` ("period F") = **the ending**
  (`$C20A` -> bank 6 `$A5C6`), then the staff credits and the title screen

Seen in MesenCE: the screen shows OPENING STAGE, A steps through the names (PERIOD 3-1 was seen), and Start begins the stage.

It can be used any number of times, but not in the boss stages (3-3, 5-3, 6-4, 7-3, 7-5, 8-4, 8-5)
or inner rooms, which run their own loops without this check. For the same reason cheat mode cannot
be switched on there.

### 3. Nothing else hidden found

- **Controller 2** is read in one place only, `$C6BC` (secret 1).
- **Reset** is not a trigger. The boot code clears all RAM except `$FC-$FF` and `$0100-$011F`, and no
  code was found that reads those as a signature or counter.
- **Title:** Select moves the cursor, Start chooses. Continue is an ordinary visible menu option.
- **Unused "theme song" option:** the title code has a third entry that shows the song's lyrics
  (bank 6 `$A963`, `$A719`; bank 3 `$B284`), but only if `$02F8` is not 0. No code that sets `$02F8`
  was found, so it looks unreachable without a memory-editing cheat.
- **Unused demo recorder** at bank 5 `$B051`; nothing was found that calls it.
- Pause, demo, game over, intro and item screens only test ordinary buttons.

### Not covered / uncertain

- Indirect or computed accesses to the pad variables were not exhaustively searched for.
- Wall walking off the top edge, seen in MesenCE: the row `$6F` goes 0, -1, -2, then he is back at the bottom row (11)
  of the same screen, again and again. No crash. The other edges were not measured.
- With cheat mode on, leaving the item screen can still use up two item kinds (`$E7F5-$E819`), and
  from 0 the count wraps to 255: `$E817` is a plain `dec` and nothing tests for 0 first.
- The description of enemy type 5 comes from decoding its graphics as loaded for stage 1-1.
