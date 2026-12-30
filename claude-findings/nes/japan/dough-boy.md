# Dough Boy (J)

Dough Boy (Japan).nes

- MD5: d302894a6a4e738282e77960739f23a0
- SHA1: 4a2be60acf2ee2dd8b4fa8ee3fb617a3fd884913
- SHA256: c3073d092de47cfc4beb4f97d71d5c1a48389687dab6112c51a045260b3007ba

## Secrets

### 30 lives

Hold exactly **A + B + Left** on **controller 2** while you switch the console on. You have 30 lives instead of 4 in every game until you switch it off. Reset is not enough.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8066, RESET $8000, IRQ $FD96.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$09`/`$0A` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$9C49 `lda $0A; and #$CF; cmp #$C2` stores $1E in `$0104`, which goes to `$62` ($9CD1). `$0106` = $66 marks a Reset.

Seen in MesenCE: `$62` = $1F in the first stage (one is added when a stage begins).
