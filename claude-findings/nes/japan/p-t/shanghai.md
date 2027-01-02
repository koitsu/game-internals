# Shanghai (J)

Shanghai (Japan).nes

- MD5: 4f1723a5115860a3ccaeb3723880e79f
- SHA1: f96a59ca84cda995e428e26c912559b78b073ab4
- SHA256: ba8be382d8d7fc9a3351e4b7b3a843cce7f9dcd8d3d4e787dbd4b9411b4bcc2a

## Secrets

### The names of the makers

On the title hold exactly **B + Select + Up + Left**. The list of the people who made the game begins. (It also comes by itself after about 20 seconds.)

Confirmed: tried in the emulator.

### Hidden message

1. While the names are shown, hold exactly **A + B + Select + Down + Right**.
2. A hidden screen appears: KING FISHERS TOURING CLUB BY DON GAVACYO LUCKY.
3. **Start** leaves it.

Confirmed: tried in the emulator.

## Technical details

Mapper 93, 8x16K PRG, no CHR ROM. NMI $FD00, RESET $FD82, IRQ $FD63.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: held `$F7`/`$F8`, new `$F5`/`$F6`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden screens

Bank 5 $80D2 `lda $F7; cmp #$6A`; $821E and $826E `cmp #$E5`, then $8291, text at $82D4.

Seen in MesenCE (2026-12-26): both screens.

An early version of the game is on a disk of the makers (`sunsoft-dev-disk-lot-j226i22-no-3-fds.md`). These two button codes are not in it.
