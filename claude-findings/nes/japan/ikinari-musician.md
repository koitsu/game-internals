# Ikinari Musician (J)

Ikinari Musician (Japan).nes

- MD5: ae9d5c917d0751039aad7b13df65377a
- SHA1: 83928da354892a7d19dd56034f10fb75d4e6abb3
- SHA256: 488fe8ae35c3bcd0ac7173e0297673b01226c5fadbae76143b15a57f51d8740e

## Secrets

### Hidden choice: BOY, GIRL, OLD, W/B TV

A hidden line appears on the first screen. It changes the colors of the game; W/B TV turns the picture black and white.

1. Start the game and wait for the first screen with the menu.
2. On controller 1, press **A, A, B, B, Right, Left, Select**. Press each button exactly as often as shown and nothing else.
3. The hidden line appears. Choose with **Left** and **Right**: BOY, GIRL, OLD or W/B TV.

Pressing **Select** or **Down** again takes the line away. If it does not work, press **Reset** and start over, because extra presses spoil the count.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $92FB, RESET $8003, IRQ $9361.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: not found by the scan.

### Buttons, read by hand

Correction: the scan did not find the pad routine. It is at bank 1 $D2D6 to $D316 (`$08` = 0 for controller 1, 1 for controller 2; result in `$09`). A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: hidden color line

The loop of the first screen at bank 0 $80B2 calls $CF78 with the handler table at bank 0 $816A: A $818A, B $8194, Select $8241, Start $8238, Up $81A5, Down $81BD, Left $81C7, Right $81EB. The handlers count:

- A raises `$021E`.
- B raises `$021F`, only if `$021E` = 2.
- Right raises `$0220`, only if both are 2.
- Left raises `$0221`, only if `$0220` is also 1.
- Select and Down ($8247) check for 2, 2, 1, 1 and then set `$021D` = 1.

After that Left and Right ($8208) change `$021C` from 0 to 3. The names are at bank 0 $835E. Bank 1 $CBD6 uses the number to choose the colors; W/B TV sets `$71` = 1, which switches on the grayscale bit of $2001. $8280 clears everything again.

### Result: not checked

The scan did not find where this game keeps the buttons, so nothing can be said about secret codes. The code has to be read by hand.

Seen in MesenCE (26 December 2026): the hidden line came up at the top left with BOY; `$021D` = 1. The other three choices were not tried.
