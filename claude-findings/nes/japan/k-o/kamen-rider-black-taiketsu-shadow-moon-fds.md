# Kamen Rider Black - Taiketsu Shadow Moon (J) (disk)

Kamen Rider Black - Taiketsu Shadow Moon (Japan).fds

- MD5: 4bbe62896bc3e105d82c56dfd9e478a9
- SHA1: a9e7e53cb13da3f8ff1eb27560e4543b6cc2f11f
- SHA256: e7b18ea382d5f9e95e90d8f1823b89417f1ce4632eb1d006938a8e9213132c1c

## Secrets

### See the endings

You need two controllers. Leave side A of the disk in the drive.

1. Wait for the title screen with START and CONTINUE.
2. On **controller 2** hold **A + B** and one direction:

| Direction | What you see |
|---|---|
| **Up** | the good ending: Rider on his motorcycle at the sea, and the text RIDER TRIUMPHED OVER HIM, BUT ... |
| **Down** | the bad ending: a sword goes through the earth, and the text THE EARTH WAS KNOCKED DOWN TO GORGOM |

3. Keep holding them and press **Start** on controller 1.

Confirmed in the emulator. Only the beginning of the good ending was watched.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

Pad routine: the controllers are read at file 6 $83AA. Buttons in `$55`, `$03`, `$56`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

File 11 $A6BA, when Start is pressed on the title screen: `$56` (controller 2) with both bits of $C0 and Up or Down put 5 or 4 in `$E4` (the number of the scene) and 6 in `$6B`. $A310 chooses between the same two numbers, by the counter `$70`.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): with A + B + Up on controller 2 `$E4` = 5, with A + B + Down 4, and `$6B` = 6. Without them the normal game starts with `$E4` = 3. The same buttons on controller 1 did nothing. When the disk was turned to side B, the game stopped with "A.B SIDE ERR 07".
