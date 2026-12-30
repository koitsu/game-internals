# Zombie Hunter (J)

Zombie Hunter (Japan).nes

- MD5: 26934541d95f88eb4c153495d896e38f
- SHA1: 98513a9fc9d34240b887ea0a48421c14bffec54d
- SHA256: ac51b2275fae2867b8511478192f9d8312f5b16f46fd5335ab72e9a273ea32c8

## Secrets

### Use the console as a clock

The game contains four clocks. You can use them to limit your playing time, for example.

1. Hold **A + B + Start** and one more button from the table.
2. While you hold them, switch the console on or press **Reset**.

| Extra button | What opens |
|---|---|
| **Right** | TIMER, counts minutes and seconds. You choose one of 16 times |
| **Left** | STOPWATCH with TIME and LAP |
| **Down** | GAME CLOCK, one clock each for 1P and 2P. You choose a time in hours |
| **Up** | COUNTER with minutes and seconds |

3. Choose the time and press **Start** (or **A**). In the test the picture was only green until then.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $FFDC, RESET $FF00, IRQ $FF00.

Status: **from code; all four tools were run in MesenCE.**

Pad routine: the controllers are read at bank 6 $8589. `$3A` new, `$38` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: hidden clock tools

**Hold A+B+Start and one more button while you switch on or press Reset** ($E004, $E013).

| Extra button | What opens |
|---|---|
| Right | **TIMER** with minutes and seconds ($E038). You choose one of 16 times |
| Left | **STOPWATCH** with TIME and LAP ($E366) |
| Down | **GAME CLOCK** ($E51A). You choose a time in hours |
| Up | **COUNTER** with a time in minutes and seconds ($E9B1) |

The screens also show HI.SCORE. They have nothing to do with the game: the makers added them so you can use the console
as a clock, for example to limit your playing time.

Seen in MesenCE: all four open. TIMER and COUNTER start at 00:15, and the GAME CLOCK has two clocks, 1P and 2P. While you choose the time, the picture
was only green in my test; Start (or A) brings up the display.

### Other checks

| Where | What it does |
|---|---|
| Bank 0 $80B2 | Up+B at certain places leads to $9710. It looks like the way to open a door, so it is normal play |
