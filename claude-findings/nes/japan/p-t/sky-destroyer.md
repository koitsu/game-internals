# Sky Destroyer (J)

Sky Destroyer (Japan).nes

- MD5: 0ef4c02871817980fe54eb08252fd3c9
- SHA1: 850b769e79f5108d340f294c55d65e64151c3842
- SHA256: f973676a4b13f97292e12ae19e9317730b2a8b0c323fc9bea7da63b1f38dcfa4

## Secrets

### Your plane takes no damage

1. Hold **Start + Select** and switch the game on.
2. Let go and play. Hits do not damage the wings.

Confirmed: tried in the emulator.

### Harder: your plane shoots slowly

1. Hold **A + B** and switch the game on.
2. Let go and play. When you hold A, the time between two of your shots is about three times as long as usual.

All four buttons together (A + B + Select + Start) give both effects.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C02E, RESET $C000, IRQ $C0AA.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 0 $C0DD. Buttons in `$1C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Test mode at power-on

$C010 reads the controller once at power-on: **Start + Select** adds 1 to `$00`, **A + B** adds 2. After that the program always goes to $C0A5, which counts `$88` for ever while the picture is made by the interrupt. So the four values 0 to 3 of `$00` choose a mode of the game (bit 0 is read at $C8FC). What changes was not worked out.

Seen in MesenCE (26 December 2026): Start + Select at power-on gives `$00` = 1, A + B gives 2. The title and the start of scene 1 looked the same in all cases.

### Read again: what the two switches do

- `$00` = 1 (Start + Select): $C8FC sets `$75` and `$76` to 0 in every frame of play. $F028-$F054 write the hits there: `$75` = left and right wing (both = 3 ends the flight at $D1DE), `$76` = number of hits; $D74A and $D780 draw the damage. So the damage is wiped out at once. A direct hit that goes through `$C7` is another way to lose and is not blocked.
- `$00` = 2 (A + B): $D38F puts $14 (20 frames) instead of `$63` (7 or $12) into `$62`, the wait before the next object of `$0420` appears ($D37A). Corrected after a test: these are your own shots, not enemies. $D37F needs A held, and `$60` counts your shots in the air (3 at most).
- `$00` = 3: both.

To test: power-on with Start + Select (`$00` = 1), let a wing be hit: `$75` and `$76` stay 0. With A + B (`$00` = 2): `$62` starts at $14.

Seen in MesenCE (26 December 2026): Start + Select at power-on, then 5,100 frames of scene 1 without touching the controller: `$75` and `$76` stayed 0 and the plane was still flying. Without the switch the same flight ended with GAME OVER (`$75` = 2, `$76` = 1).

Seen in MesenCE (26 December 2026): scene 1, A held for 5 seconds. Without the switch a shot leaves every 8 frames until three are in the air (`$62` = 7). With A + B at power-on (`$00` = 2) `$62` starts at $14, and there was never more than one shot in the air. All four buttons together: see below.

Seen in MesenCE (31 December 2026): all four buttons at power-on: `$00` = 3. With A held `$62` started at $14, and after 4,000 frames of scene 1 `$75` and `$76` were still 0. The other button tests are title, pause, steering, A and B.
