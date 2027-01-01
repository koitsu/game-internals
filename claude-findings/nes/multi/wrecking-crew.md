# Wrecking Crew (World)

Wrecking Crew (World).nes

- MD5: 34696fd23e71282b92ceb5dadf1ea36a
- SHA1: 444ad5a33aecc1a2f59df3d91517b948a39235ec
- SHA256: 2ff140b5c71cd75495f3d446695758dc9dc0575fac8c73e8783d0a1948bdadfe

## Secrets

### Fill the whole board in DESIGN

In the editor for your own stages, controller 2 fills the board with one piece.

1. On the title choose **DESIGN**, then DESIGN again in the menu.
2. On **controller 2** hold exactly one of these pairs. Let go before the next one.

- **A + Right**: empty
- **B + Down**: grey walls
- **A + Up**: bombs
- **A + B**: the empty board of the beginning
- **A + Down**, **A + Left**, **B + Right**, **B + Left**: four other pieces
- **B + Up**: loads the stage of the game whose number is set, so that you can change it

Confirmed: A + Right, B + Down, A + Up and A + B were tried in the emulator. The others come from reading the code.

### A longer demo

1. Leave the title alone until the demo begins, and count from its first screen, MARIO START!
2. Now hold exactly **A + B** on controller 1 and **Up** on controller 2.
3. On controller 2 change to **Down** after 26 seconds, to **Left** after 35 seconds and to **Right** after 46 seconds. Let go after 55 seconds.

The demo then goes on about half a minute longer instead of going back to the title.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $9BB7, RESET $9ACD, IRQ $9ACD.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$18`/`$19` held, `$1A`/`$1B` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- DESIGN: $B41D-$B49C; `$49` waits for the buttons to be let go.
- Demo: $A725 compares `$18` with $C0 and `$19` with a table of four directions, each time in one single frame, about 1368, 1746, 2612 and 2977 frames after the screen MARIO START! appears.

Seen in MesenCE (31 December 2026): with the buttons held as above $A73B ran four times, and Mario went on working where the ordinary demo was back at the title. Without buttons the first compare at $A725 failed and it never ran.
