# Akuu Senki Raijin (J) (disk)

Akuu Senki Raijin (Japan) (Disk Writer).fds

- MD5: 9e7224595700636f69734e5b0e4a86dc
- SHA1: f43863b8b24a21455151f957a0e99ef48ab711f8
- SHA256: 2551957a85526801307855711f85e05666fe2b3e7f80184dade314f96eeb5d47

## Secrets

### Four special names

These names work only in the **third** of the three places for a name. Enter the name there, then start the game with it. The game looks at the name when it starts.

| Name | What you get |
|---|---|
| **APPLE-2C** (with the minus sign) | you can give yourself every weapon: press **Start**, then **B** on the line WEAPON. In the list choose with **Select** and press **Up**. The first press gives you the weapon, the next ones change its strength |
| **SEILANE** | the same, and your energy never runs out: when it reaches 0 it goes back to 200 |
| **PHOTO** | both of that, but other buttons for the weapon screen: **Select** opens the menu, **Down** and **Right** choose |
| **GOJIRA** and one of the digits 1 to 4 | no effect was found |

Confirmed: tried in the emulator. The other buttons of PHOTO come from reading the code.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at file 1 $82D4. `$F5` = new buttons of controller 1, `$F7` = held; `$F6` and `$F8` (controller 2) are never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret names

When a name is entered in the third slot (`$059E` = 2), file 2 $C01F compares it with four words. With the letters in order (A = $E5) and the digits before them (minus = $DA, 0 = $DB, 1 = $DC) the tables read:

| Name | Table | What is set |
|---|---|---|
| APPLE-2C | $C090 | `$E0` = $40 |
| SEILANE | $C098 | `$E0` = $C0 |
| GOJIRA and one more character (value $DC-$DF, by the same order 1 to 4) | $C09F | `$03FF` = 0 to 3 |
| PHOTO | $C0A5 | `$E1` = $20 and `$E0` = $C0 |

- Bit 6 of `$E0`: file 1 $90F9, $92E9 and $9324 then react to **Up** and turn bits in the unit list `$0126,y` / `$012B,y` on and off.
- Bit 7 of `$E0`: file 1 $86C3 sets the amount `$0121` to $C8 (200) where it would otherwise reach 0; file 10 $B95C and $B986 skip a check.
- `$E1`: file 1 $8E9A then reacts to **Select**.
- The use of `$03FF` was not found by a direct search. What the four names look like in play is not known.

### Read again in the code (26 December 2026)

When it counts: file 2 $BDB5 is the start of the game with the chosen name. It copies `$059E` (0 to 2, the place) to `$0120` and calls $C01B, which looks at the names only when `$059E` = 2. The name is at `$0388` + $618E(place) + 1, 8 letters.

- `$0121`/`$0122` is the energy as a 16-bit number. File 1 $86A9 takes the damage away; at 0 or below $86C3 sets it to $C8 when bit 7 of `$E0` is set, otherwise bit 5 of `$5F` (dead) is set.
- `$0126,y` with y = `$0679` (the chosen weapon) holds two bits: bit 6 = you have it, bit 7 = second strength. File 1 $90F9: a new press of Up (`$F5` & 8) sets bit 6 the first time and flips bit 7 after that; `$0136,y` = $1E (30, its amount). The same code is at $92E9 and $9324 for other places.
- `$E1` is the button that opens and closes the weapon screen (file 1 $8E98; bit 6 of `$5F`). Normal: $10 = Start (set at $603E), and then `$E2` = `$E3` = $20, so Select moves the choice in it ($9034, $908A, $90C3, $926B). With PHOTO `$E1` = $20: Select opens it, `$E2` = 4 (Down) and `$E3` = 1 (Right) move the choice. The code for Up is a part of this screen.
- `$03FF` (GOJIRA) is written at $C044 and read nowhere in the files of the disk, also not through other addresses that could be found.

To test: name APPLE-2C in the third place, start: `$E0` = $40. SEILANE: `$E0` = $C0. PHOTO: `$E1` = $20 and `$E0` = $C0. GOJIRA1: `$03FF` = 0. In play open the weapon screen and press Up: bit 6 of `$0126` + `$0679` = 1.

Seen in MesenCE (26 December 2026): places 1 and 2 were filled with the name A, the special name was put in place 3 and started. SEILANE: `$E0` = $C0. PHOTO: `$E0` = $C0, `$E1` = $20. APPLE-2C: `$E0` = $40. The name APPLE03C, which stood here before, did nothing: the first reading of the digits was wrong by one. The weapon screen was not opened and GOJIRA was not tried.

Seen in MesenCE (26 December 2026): in play with `$E0` = $C0 (written by hand, the value of SEILANE). Start shows the menu WEAPON, SHIELD, CONTROL; **B** opens the chosen line ($8F02; this step was missing before). In the list Select went to an empty place and Up put a weapon with 30 there; a second Up changed bit 7. In this way all five weapons were there. The energy: `$0121` was set to 2 and the damage routine $86A9 was called by hand; $86C3 ran and the energy was 200 again.

Read again on 31 December 2026: the other places are play, the weapon screen, the menus and the names, each for one button. No other code was found.
