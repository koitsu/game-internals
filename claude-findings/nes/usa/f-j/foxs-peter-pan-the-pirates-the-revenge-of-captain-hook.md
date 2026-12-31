# Fox's Peter Pan & the Pirates - The Revenge of Captain Hook (U)

Fox's Peter Pan & the Pirates - The Revenge of Captain Hook (USA).nes

- MD5: 2529954bc1fa7816193a8916024a1c56
- SHA1: afdaf8ba861e91123710b5aa7d9f9b94a30f5fcf
- SHA256: 8eca05e763888a8b54213592af2dbc6e6ca4e37d3375b739d4e33ce32d1431d3

## Secrets

### Start at a later stage

On the title screen:

1. Hold **Select and B**.
2. While you hold them, tap **A**. Every tap moves the start one stage further, at most eight times. Wait about half a second between the taps.
3. Let go of everything and press **Start**.

Without a tap you start at the first stage, with four taps at the fifth, with eight taps at the ninth (the pirate ship). The screen shows nothing while you count, but do not wait too long: after a while the game starts by itself.

Confirmed: tried in the emulator. None, four and more than eight taps were tried; each time the game started at the right stage. The stages in between come from the code.

## Technical details

Mapper 1, 8x16K PRG, 8x8K CHR. NMI $D577, RESET $C000, IRQ $D7F3.

Status: **read in the code; tried in MesenCE.**

Buttons: `$00` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Title loop at $C53F. $C568-$C579: Select (20), A (80) and B (40) all held in `$00`; $C586 adds 1 to `$63` unless it is already 8.
- Start (10) at $C559 leaves the loop; $C5BA loads `$63` as the stage and calls $CB0A, which allows 0 to 8.
- A alone ($C58B) switches between the title and a second screen with `$62`.
- `$0655` = 9 ends the loop without a button ($C542): the demonstration starts, `$0658` = 1.

### Seen in MesenCE

`$63` = 00, 04 and 08 after no, four and ten taps. After Start: the first forest, a blue forest, the ship.
