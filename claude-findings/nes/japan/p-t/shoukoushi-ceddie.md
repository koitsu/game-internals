# Shoukoushi Ceddie (J)

Shoukoushi Ceddie (Japan).nes

- MD5: 3ebdb7adb3cd2d540c295bda8682a870
- SHA1: 998ce022dd4895daf6c7cc560b80baf58f233030
- SHA256: 06bbff6dddba577cac960a3df75d6c9ad3d0862073067ede0cb8f64a6ab849f1

## Secrets

### Sound test

1. Hold **A + B + Select + Start** and switch the game on.
2. The screen is empty and has one colour. Let go.
3. Each press of **A** plays the next piece of music, each press of **B** the next sound effect.

It never ends, so switch off or press Reset to play the game.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FF82, IRQ $FF81.

Status: **read in the code; confirmed in MesenCE.**

`$14` held, `$16` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 15 $F4A2 (a copy in bank 7 at $B4A0): `$14` = $F0 enters the loop; A plays number `$0100` through $F95C, B number `$0101` through $F9C8 ($F9B8 in the copy). It is called at the start of the program (bank 15 $F101 `jsr $F49F`), which reads the controller once. Bank 7 and bank 9 hold an older copy ($B0FF).
- Microphone, bank 15 $DD91: with an address in `$7E60`/`$7E61`, noise sets `$7E5F` and the program goes on at that address ($DC64). This is an ordinary way to answer in the story.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): the program came to $F4A2 in the third frame after power-on. With the four buttons held it stayed there; two presses of A ran $F4C3 (`$0100` = $82) and one of B ran $F4D4 (`$0101` = 1). Without the buttons the opening followed. An earlier note here took the numbers at $CF47 for the address of the test; they are the address of a room ($C4F4).
