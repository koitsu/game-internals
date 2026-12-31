# Moe Pro! - Saikyou Hen (J)

Moe Pro! - Saikyou Hen (Japan).nes

- MD5: 07ed576edac49d839231aa2fba840126
- SHA1: 70941753352506bf0dc654d01ae539ed1e6fb60f
- SHA256: 64fe3086367723b42a2d35a0923e0da7cc2ff991587b8caaba2300247a189e71

## Secrets

### Sound test

On the title menu hold **A + B** on **controller 2** and press **Start** on controller 1. By the code a sound test starts: controller 1 **Left / Right** choose an effect and **A** plays it; on controller 2 the same buttons play the music.

Not confirmed: in our tries the game went on to the team selection as usual.

## Technical details

Mapper 18, 16x16K PRG, 16x8K CHR. NMI $E12D, RESET $FDDB, IRQ $E1E8.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$32` controller 1, `$35` controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test

Bank 10 $A642 `lda $35; and #$C0; cmp #$C0`: `$2E` = $83, `$2F` = 2, then $8959. Effect number `$92`, music `$93`.

Seen in MesenCE (2026-12-26): A + B on controller 2 held before or pressed together with Start on the menu START / CONTINUE led to TEAM SELECT. The check may belong to the picture before that menu.
