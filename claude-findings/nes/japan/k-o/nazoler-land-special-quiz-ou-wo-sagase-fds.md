# Nazoler Land Special!! - Quiz Ou wo Sagase (J) (disk)

Nazoler Land Special!! - Quiz Ou wo Sagase (Japan).fds

- MD5: 7cba45f117815e9ce216d465db89caef
- SHA1: 03156138d89492f269f1f9cacd8f52f01d93c2b3
- SHA256: 34dc8b8dc4ae2ed60ec55d89e4796c68ead61ffa1c13b31150d3d954088b66b3

## Secrets

### Message from the staff

In two places a text waits for A. Hold **A + B + Down** on controller 2 and press **A** on controller 1. Another text comes that you never see otherwise.

- **Nagoya** (first area): somebody secretly gives you a scale of the golden shachihoko (キンのシャチホコの ウロコ). The hidden text thanks four people of the staff: Nakanishi-kun, Yamazaki-kun, Nakagawa-kun, Mouri-kun, "otsukaresama" (thank you for your work).
- **Okinawa** (fourth area): the text that welcomes you to Okinawa. The hidden text is an advertisement: "1988.4.1, Tokyo - Okinawa Cannonball Run, the entries close soon!" The date is April Fools' Day.

They do not help in the game.

Partly confirmed: the text in Nagoya came in the emulator with these buttons, and not without them. The player was put there by hand. The one in Okinawa comes from reading the game's code.

## Technical details

Status: **read in the code; Nagoya confirmed in MesenCE, Okinawa from code only. The two places were not reached by playing.**

The disk system BIOS reads the controllers. `$F5` new on controller 1, `$F8` held on controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden texts

- `$A28A` waits for A on controller 1 (`$F5`). When A comes while `$F8` is exactly `$C4`, `$A0` becomes `$FF`, otherwise it stays 0.
- `$A0` is only tested after four texts: file 6 (area 1) `$C2FA` and `$C309`, after texts `$31` and `$32` (place `$19`), leads to text `$13`; file 9 (area 4) `$C13F` and `$C14E`, after texts `$38` and `$39`, leads to text `$3A`.

- The place is in `$70`. The texts of an area are in a table at $B7D1. File 9: text `$38` and `$39` are at $BD27 and $BD2F, text `$3A` at $BD3F: 1988.4.1 / トウキョウーオキナワ キャノンボールラン / エントリー / シメキリせまる!

### Seen in MesenCE

Seen in MesenCE (31 December 2026): `$70` = `$19` was written by hand at $9E6C at the start of a game. Text `$31` came; with A + B + Down held on controller 2, A led to text `$13`, without them the game went on as usual. The next screen had the title 名古屋 (Nagoya).
