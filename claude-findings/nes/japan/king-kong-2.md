# King Kong 2 - Ikari no Megaton Punch (J)

King Kong 2 - Ikari no Megaton Punch (Japan).nes

- MD5: 76e9dd327984b3ca85273fbf4d2bed22
- SHA1: 76e5f0b3d873c375c7db7a103060befcd5c40d7a
- SHA256: e530b702071c24ef6d49041badcca2fcbd5505ab61d81b35257af35655c4e6f4

## Secrets

### A message for your playing time

1. Finish the game and wait for the last screen, which shows PLAY TIME.
2. Hold exactly **A + B**.
3. A message and a number appear. There is a different one for each hour you needed, from 0 to 23. For example:

| Hours | Message |
|---|---|
| 0 | KIMI WA TENSAIDA 573 ("you are a genius") |
| 1 | NAKANAKA NO MONDA 291 ("quite good") |
| 23 | KIMIMO SHITSUKOINA 4517 ("you really don't give up") |

Confirmed: tried in the emulator. (The end of the game and the hours were set by hand.)

### Hidden message at the start

1. Hold **A + B** while you switch the console on or press **Reset**.
2. The game tests itself and shows KINGKONG ONE and KONAMI ONE.

Confirmed: tried in the emulator.

## Technical details

Mapper 75, 8x16K PRG, 16x8K CHR. NMI $E36C, RESET $E25B, IRQ $E3C3.

Status: **from code; the checksum test was run in MesenCE, the message was not.**

Pad routine: the controllers are read at bank 7 $E505. `$F5` new, `$F7` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a message for your playing time

**On the last screen, which shows PLAY TIME, hold exactly A+B** (bank 5 $91C8).

A message and a number appear. There is one for each hour you needed, from 0 to 23. Examples:

| Hours | Message |
|---|---|
| 0 | KIMI WA TENSAIDA 573 ("you are a genius") |
| 1 | NAKANAKA NO MONDA 291 ("quite good") |
| 23 | KIMIMO SHITSUKOINA 4517 ("you really don't give up") |

573 can be read "ko-na-mi".

### Secret: checksum test

**Hold A+B while you switch on or press Reset** ($FAC0).

Seen in MesenCE: the screen says KINGKONG ONE and KONAMI ONE.

Seen in MesenCE (26 December 2026): the ending was started by hand in the first world (`$20` = 4, `$21` = $1A, `$60` = 0). The names of the makers roll by for about 48 seconds, then THE END and PLAY TIME come. A+B held there for 0 hours: KIMI WA TENSAIDA 573. With `$07E9` = $17 (23 hours) by hand: KIMIMO SHITSUKOINA 4517. Without the buttons no message. The buttons are looked at only once, 2 seconds after the page came (`$6B` = $78 frames).
