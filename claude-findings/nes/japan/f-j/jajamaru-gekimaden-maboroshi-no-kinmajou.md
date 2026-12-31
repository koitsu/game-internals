# Jajamaru Gekimaden - Maboroshi no Kinmajou (J)

Jajamaru Gekimaden - Maboroshi no Kinmajou (Japan).nes

- MD5: 7b88c5976483d424e9acac003e946a1f
- SHA1: 909ea44da2b704e88b4058631b985897cd6ae41c
- SHA256: fd07ba29cc9da86181eb23fa3697f5a556ca97abed6f264f83178050770e4093

## Secrets

### Three hidden button codes on controller 2

There is one room in the **fifth stage** where the game listens to controller 2. It is a room with light brick walls, some jars and two things like small shrines at the top. Enter one of these there, ten buttons without a mistake:

| Code | What it does by the code |
|---|---|
| **Up, Down, Up, Down, B, Left, Right, Right, Left, A** | touching things there changes the music, through 28 pieces: a music test |
| **Down, Down, Up, Up, Right, Left, A, Right, B, Left** | touching things there fills up the second gauge |
| **A, Up, Up, Down, Right, B, Down, Left, Right, Left** | touching things there fills up the first gauge |

A wrong button starts the list again. How to walk to this room was not found out.

Partly confirmed: in the emulator the room was opened by changing memory, and the game accepted all three codes there. What they do comes from reading the code.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $F6C0, RESET $FB71, IRQ $F6E9.

Status: **read in the code; the three codes tried in MesenCE.**

`$85` new on controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 6 $A2CF, called from bank 7 $DF51, only with `$05A7` = 4 and `$0455` = $19: `$85` is compared with one of three lists; the first button (Up, Down or A) picks it. The lists are in 8K bank 6 at $9FD3, $9FBF and $9FC9 (pointers at $A330), the position is `$062F`, the result (1, 2 or 3) goes to `$0630`.
- Bank 3 $A624: 1 = next number of `$BA`, 0 to $1B, played through $FAF4; 2 = $DECD, which counts `$0411` up to `$0410`; 3 = $DEB2, which counts `$040F` up to `$040E`.
- Bank 3 $A83C to $A850: each code makes only its own things in that place react.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): the start area of the fifth stage (table at bank 7 $C1B7, byte 4) was changed from $15 to $19 in memory and `$0400` kept at 4. The game then opened the room with `$05A7` = 4 and `$0455` = $19. The codes on controller 2 set `$0630` to 1, 2 and 3; without a code it stayed 0. The player stood outside the walls, so nothing there could be touched. Bank 3 $A62B did not run, also not with `$04B4` and `$05EA` set by hand, so the effects are not confirmed.
