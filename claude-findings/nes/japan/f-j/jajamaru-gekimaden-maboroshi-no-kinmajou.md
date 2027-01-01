# Jajamaru Gekimaden - Maboroshi no Kinmajou (J)

Jajamaru Gekimaden - Maboroshi no Kinmajou (Japan).nes

- MD5: 7b88c5976483d424e9acac003e946a1f
- SHA1: 909ea44da2b704e88b4058631b985897cd6ae41c
- SHA256: fd07ba29cc9da86181eb23fa3697f5a556ca97abed6f264f83178050770e4093

## Secrets

### Three hidden button codes on controller 2

There is one room in the **fifth stage** where the game listens to controller 2. It is a room with light brick walls, some jars on the left and two things like small shrines at the top. The door is in a small brown hut at the left edge of its screen, with trees on the left and below it and a second hut a little further up.

1. Go into the room and enter one of the codes on controller 2, ten buttons without a mistake. A wrong button starts the list again.
2. **Leave the room and go in again.** Now somebody stands in the middle of the room.
3. Walk up to them and touch them.

| Code | Who comes, and what happens when you touch them |
|---|---|
| **Up, Down, Up, Down, B, Left, Right, Right, Left, A** | a blue figure: each touch plays the next of 28 pieces of music, a music test |
| **Down, Down, Up, Up, Right, Left, A, Right, B, Left** | a figure in light colours: a touch fills up the second gauge |
| **A, Up, Up, Down, Right, B, Down, Left, Right, Left** | two figures side by side: a touch fills up the first gauge |

Without a code the room stays empty.

Confirmed: in the emulator all three codes were entered, the figures came, the music changed and both gauges were filled. The hero was brought to the door by hand, so the way to this screen of the fifth stage is not described here.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $F6C0, RESET $FB71, IRQ $F6E9.

Status: **read in the code; the three codes run in MesenCE, with the hero brought to the door by hand.**

`$85` new on controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 6 $A2CF, called from bank 7 $DF51, only with `$05A7` = 4 and `$0455` = $19: `$85` is compared with one of three lists; the first button (Up, Down or A) picks it. The lists are in 8K bank 6 at $9FD3, $9FBF and $9FC9 (pointers at $A330), the position is `$062F`, the result (1, 2 or 3) goes to `$0630`.
- Bank 3 $A624: 1 = next number of `$BA`, 0 to $1B, played through $FAF4; 2 = $DECD, which counts `$0411` up to `$0410`; 3 = $DEB2, which counts `$040F` up to `$040E`.
- Bank 3 $A83C to $A850: each code makes only its own things in that place react.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): the start area of the fifth stage (table at bank 7 $C1B7, byte 4) was changed from $15 to $19 in memory and `$0400` kept at 4. The game then opened the room with `$05A7` = 4 and `$0455` = $19. The codes on controller 2 set `$0630` to 1, 2 and 3; without a code it stayed 0. The player stood outside the walls, so nothing there could be touched.

The door is in the table at $D0B2: screen `$0446` = 6, x $20 to $3F, y $70 to $7F, room $19. With `$0446`, `$04AE` and `$04AC` set by hand at $CFC4 to $CFC8 the hero went in through it. The four figures are at bank 3 $A308 and are made when the room is entered.

Seen in MesenCE (31 December 2026): code, out, in again, then three touches. Code 1: $A63D ran 3 times, `$BA` 0 to 3. Code 2: $A64D ran 3 times. At this point `$0410` is still 0, so there is nothing to fill; with `$0410` = 8 and `$0411` = 2 set by hand `$0411` rose to 8, and without the code it stayed at 2. Code 3: $A656 ran 3 times, `$040F` rose from 2 (set by hand) to 8. No code: nobody there, $A62B never ran.
