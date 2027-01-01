# Senjou no Ookami (J)

Senjou no Ookami (Japan).nes

- MD5: afacac2a010fc69124a4c043a48fdb47
- SHA1: 219cfc1ddc931f03e5289bf704fed7c6a3af6a92
- SHA256: 4444380fe449b1f2c5b2ea98356ff6ec470a45e22fa9bc717e64a9c394faff84

## Secrets

All codes are for **controller 2** on the title screen, while controller 1 is not touched. Every press and every release counts, so press one button at a time.

### Stage select

1. Play one game first and lose it. Only then can 1P CONT be chosen.
2. On the title press on controller 2: **Left, Right, A, B, A, Down, Up**. Be quick, the title stays for only about 6 seconds.
3. On controller 1 hold **A** and press **Select**. The number of the stage appears and goes up, for example 1-2 or 1-3. It runs on while you hold Select. Let go of both.
4. Hold **Select** alone until the cursor is on **1P CONT**.
5. Hold **Start** for half a second. You begin at that stage.

With 1 PLAYER the game always begins at 1-1. Stage 2-1 looks like 1-1.

Confirmed: tried in the emulator.

### Freeze the enemies

1. On the title press on controller 2: **B, Down, Up, A, Left, Left, Right**. Be quick, the title stays for only about 6 seconds.
2. Hold **Start** for half a second to begin.
3. In play press **Select** on controller 1. All enemies and shots stand still, but you can walk on.
4. Press **Select** again to let them move.

Confirmed: tried in the emulator.

### Paint the game in your own colours

The freeze above is really a tool of the makers for the colours.

1. Enter the code for the freeze, begin a game and press **Select** in play.
2. While all stands still, hold a direction on **controller 2**. A list of 16 colours, with their numbers, appears over the picture.
3. **Up** and **Down** choose a colour of the list, **Right** and **Left** change it. The picture changes at once.
4. Press **Select** on controller 1. The game goes on in the new colours.

With a few seconds of Right the desert turns into snow.

Confirmed: tried in the emulator, with the switch of the code set by hand. The code itself was confirmed earlier. Without the code nothing happens.

### All hidden entrances are open

Normally you must throw a grenade near an underground entrance to find it.

1. On the title press on controller 2: **Left, Left, Left, B, B, A, A, A, A**. Be quick, the title stays for only about 6 seconds.
2. Start the game. The hidden entrances are visible from the start.

Confirmed: tried in the emulator.

### Codes for all four directions at once

Two more codes allow **A + Start** and **A + B + Start** at the start of a game. They need all four directions pressed at the same time, which a normal controller cannot do. We saw no use for a player in them: with the first one, A + Start only keeps the game from starting; with the second one, the game began like a normal one.

Confirmed: tried in the emulator.

## Technical details

Mapper 94, 8x16K PRG, no CHR ROM. NMI $C0AB, RESET $C06D, IRQ $0000.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $C34A. `$47` / `$48` = held buttons of controller 1 / 2.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Continue, and a special start

When a game starts, bank 7 $C565 looks at two combinations. Both work only after something in the game has set a bit in `$04C8` ($CCA4 sets them):

- **A + Start** with bit 6 set: `$04AC` = 1, most likely a continue,
- **A + B + Start** with bit 7 set: `$04AC` = $80.

`$04AC` with bit 7 set is read at bank 6 $B256: the program then takes one from `$60` and goes straight on at $B477, where it would otherwise go through the longer way at $B260. What this means for the player was not proved.

### Other places with more than one button

- bank 7 $C562: `lda 47; ldx #01; cmp #90; bne C575; lda 04C8; and #40; beq C575; stx 04AC` (A + Start)

### Read again: who sets `$04C8`

An earlier try saw `$04C8` = 0, because the codes are on controller 2. Bank 7 $CC4C, called from $C40D while the title counts down (`$04C3` other than 0) and the lowest bit of `$40` is clear. `$47` (controller 1) must be 0. The exact held value of `$48` counts, presses and releases. Progress of the sequences: `$FA` to `$FF`. The table is at $CCE4:

| Bit in `$04C8` | Buttons on controller 2 | Effect |
|---|---|---|
| $01 | Left, Right, A, B, A, Down, Up | title: A held + Select: `$049D` + 1, 0 to 15 ($C4AF, $CB99) |
| $02 | Left x3, B, B, A x4 | $EA83 does not wait for a grenade near a hidden entrance (explosion position `$0452`, test $E450); the entrance is open at once |
| $10 | A, Left x3, Up, B, all four directions, A, Right x3 | A + B on controller 2 ends a freeze ($C140) |
| $20 | B, Down, Up, A, Left, Left, Right | in play Select changes `$04AC` bit $40 ($C652, with `$60` other than 0); tested at $C0C5, $C6D4, $F639 and $F91F: the freeze and the colour tool |
| $40 | Left, B, B, Right, A + four directions, four directions | allows A + Start |
| $80 | Down, A, A, Right, B, B, Up, Up, A, Left, Left, B, Down, A + four directions twice, Right | allows A + B + Start |

To test: title, controller 2 Left, Right, A, B, A, Down, Up: `$04C8` = $01; then controller 1 A held + Select: `$049D` goes up. Or B, Down, Up, A, Left, Left, Right: `$04C8` = $20; in play Select: `$04AC` = $40.

Seen in MesenCE (26 December 2026): the code from 300 frames after power-on: `$04C8` = 1. A held and four long presses of Select: `$049D` = 4 and 2-1 on the title. After Start the game began with the landing by helicopter in the same scenery as 1-1, so the effect on the game itself is not proved. The other two codes set `$04C8` = $20 and $02.

Seen in MesenCE (26 December 2026): (1) After one lost game: code, A + Select, Select until `$5C` = 2 (1P CONT), Start for 30 frames: `$49D` = 1 and 2 stayed, and 1-2 (open ground with cars) and 1-3 (huts) began. With 1 PLAYER `$49D` goes back to 0; $C5A0 clears it when `$5C` is below 2. CONT can be reached only when `$0548` has bit 7, that is after a game. The earlier test began at 1-1 for this reason. (2) `$4C8` = $20; Select in play: `$4AC` = $50, a soldier and his shot stood still for 2,000 frames while the hero walked over several screens; Select again: `$4AC` = $10 and they moved. So the bit is a freeze of the enemies, and it was wrong that the hero only cannot be hit. A short tap of Start on the title does nothing, it must be held; the scenes seen after short taps were the demo.

Seen in MesenCE (26 December 2026): the code set `$04C8` = 2. In the demo, with `$04C8` kept at 2 by hand, the first hidden ladder was on the screen at once ($EAA2 ran in the same frame as $EA74); with 0 it was not.

Seen in MesenCE (26 December 2026): both were entered with all four directions at once: `$04C8` = $40, then A + Start: `$04AC` = 1 and the title stayed. `$04C8` = $80, then A + B + Start: `$04AC` = $80, and the game began with the helicopter as usual; `$04AC` was 0 again soon after, and $B256 did not run in the first minute of play.

Compared with the American version (Commando): the first two codes and their effects are the same there. The code B, Down, Up, A, Left, Left, Right does nothing in Commando, but freezes the enemies here.

### The colour tool

While `$04AC` bit $40 is set, bank 7 $C0C5 calls bank 6 $A720 in every frame. Every 8th frame it looks at the held buttons of controller 2 (`$48`): Right + 1 and Left - 1 for the colour `$05B0,x` ($00 to $3F), Down and Up for the line x = `$05C0` (0 to 15). Then it draws the list with sprites and writes the 16 colours to the palette. `$05C0` is 15 at first.

Seen in MesenCE (31 December 2026): `$04C8` = $20 by hand, game started, Select: `$04AC` = $50. Right held on controller 2: the list appeared and the stones, trees and plants became white and blue. Down: `$05C0` went from 15 to 1. After Select the enemies moved again and the colours stayed. Control run without the code: Select and Right on controller 2 changed nothing.
