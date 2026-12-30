# Clu Clu Land (J) (disk)

Clu Clu Land (Japan) (En) (Disk Writer).fds

- MD5: a1802300b60961f7670f60acebc88842
- SHA1: dc1b3e6c0db8d1ad94c619c310f47a28b7adf884
- SHA256: f6da24248cc9ae41c7afe9204b057b7996c24e510044bd03df09cc1193196f73

## Secrets

### 9 lives

You need two controllers.

1. On the title screen hold exactly **A + B + Right** on **controller 2**.
2. Press **A** on controller 1 to start. You have 9 lives instead of 3.

Confirmed: tried in the emulator.

### Erase the best score

Hold exactly **Right** on both controllers while you press **Reset**.

Not tried yet: this comes from reading the game's code.

The cartridge version has neither of these.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$44`/`$45` held, `$46`/`$47` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Lives: file 1 $8B66 `ldx $45; cpx #$C1` stores 9 in `$80` and `$81`. Best score: $A2DF-$A32F, `$44` = 1 and `$45` = 1 is treated like switching on.

Seen in MesenCE: 9 lives.
