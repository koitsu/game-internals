# Bases Loaded 3 (U)

Bases Loaded 3 (USA).nes

- MD5: 88bb2f96fbf7d394d48e628620118c28
- SHA1: 019b79ac742e018137c9191c7310f0919c88f1e3
- SHA256: 793b316acf4d9c8bff4d9cde4d4531a1291565b0ec2b03caaeb70f0144c96f9f

## Secrets

### Very high fly balls

Hold **A + B** on controller 1 while you switch the console on or press **Reset**. Some of the balls that are hit now fly much higher than normal, and the camera follows them up. It stays until the next Reset.

Partly confirmed: the game accepted the buttons in the emulator. The effect comes from reading the code; nobody has seen it.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $E921, RESET $FF15, IRQ $E9FE.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$34`/`$35` held, `$32`/`$33` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 15 $E825 `and #$C0; cmp #$C0` stores 1 in `$0371`. Bank 14 $9B79 then uses the tables at $A68D instead of $A67B for one group of hits (9 of 96 entries get the vertical speed $48 instead of about $27). $F827 lets the camera follow the height.

Seen in MesenCE: `$0371` = 1.

### The Japanese game with the same code

[Moe Pro! '90 - Kandou Hen](../../japan/k-o/moe-pro-90-kandou-hen.md) has the same test at Reset. There the high balls were seen in the emulator (1 January 2027): they fly almost straight up, and the camera follows them above the stands.
