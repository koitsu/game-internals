# Ganbare Goemon! - Karakuri Douchuu (J)

Ganbare Goemon! - Karakuri Douchuu (Japan).nes

- MD5: bf984cfa9780c111a8335a7d82486dd4
- SHA1: fdd84593983377a1794dedcc47da8ec0b761f03f
- SHA256: 8797eacf8fa24ce3a3e6e2d9b68e08ae17e416f4de64b6000d3f4604b2bf584d

## Secrets

### Continue after Game Over

1. While the game over countdown runs, hold exactly **A + B + Start** on controller 1.
2. You go on with 2 lives. Your score goes back to 0.

Confirmed: tried in the emulator.

### Message from Goemon

1. Hold **A + B** while you switch the console on or press **Reset**.
2. The game tests itself and shows ごえもん 1ばん and こなみ 1ばん ("Goemon number one, Konami number one"). Then it starts normally.

Confirmed: tried in the emulator.

## Technical details

Mapper 75, 8x16K PRG, 16x8K CHR. NMI $E088, RESET $E000, IRQ $E0E8.

Status: **from code; both secrets were run in MesenCE.**

Pad routine: the controllers are read at bank 7 $E373. `$04` new, `$06` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: continue

**While the game over countdown runs, hold exactly A+B+Start** on controller 1 ($F552).

You go on with 2 lives. The score goes back to 0.

Seen in MesenCE: the game goes on with 2 lives (`$20`). Without the buttons it returns to the title. I set the lives and the timer by hand to
get the game over.

### Secret: checksum test

**Hold A+B while you switch on or press Reset** ($E06B). The game goes to state 7, a test of the program and picture chips
(bank 6 $A8D6), and then starts normally.

Seen in MesenCE: the screen says ごえもん 1ばん and こなみ 1ばん ("Goemon number one, Konami number one").
