# Samsara Naga (J)

Samsara Naga (Japan).nes

- MD5: 7070117fc4a91f70e6fb237b9123f9a5
- SHA1: c7084a7b9ff91007fd76123ed0ddc724c4b3bfa6
- SHA256: ea7b0eb3e3023a41ffda476fc8a92dc1601820734419fdf6a04cde829e45cb89

## Secrets

### Sound test on the map

1. Plug in a second controller.
2. Walk anywhere on a map and press **A** for the menu.
3. Hold **B on controller 2** and choose the first line, **はなす** (talk), with **A**.

Instead of the talk a small window with a number opens: a sound test that the makers left in the game.

- **Up** and **Down** change the number by 1. **Left** adds 10, and **Right** takes 10 away. **A** plays it.
- It begins with おと, the music (1 to 47). **Select** changes to えふ, the sound effects (1 to 61), and back.
- **B** closes the window, and the game goes on.

Confirmed: tried in the emulator with music 5 and effect 3. Without the button on controller 2, はなす is the ordinary talk.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $E100, RESET $E106, IRQ $E10C.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 10 $9E5E. Buttons in `$32`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

$E080 is the mark of the save RAM (`$6010`); $E090 is the mark in front of each of the two saved games. Nothing compares the name of the player.

### The sound test

- New presses of controller 2 are in `$33` (bank 10 $9EB0). Bank 14 runs at $C000: $C103 (ROM place $8103) is the first step of はなす (`$0322` = 2, `$0326` = 0). If `$33` is exactly $02 (B), `$0326` becomes 6, and `$032A` and `$032E` become 1.
- Step 6 is bank 7 $9DDF: `$0329` = 0 music, 1 effect; `$032A` the music, at most $2F; `$032E` the effect, at most $3D. Select turns `$0329` over, A goes to step 7, B to step 5.
- Step 7 is bank 13 $9F6D: it plays music `$032A` with $E190, or effect `$032E` + $32. It plays no effect for the numbers $1D to $33, unless the music is $18 or $19.

Seen in MesenCE (31 December 2026), new game, first map: B held on controller 2: the window 01; four times Up: おと 05, and A called $E190. Select, two more: えふ 03, and A called it again. B closed the window, and はなす without the button said だれも いません. In the first two talks without the button step 6 never ran.
