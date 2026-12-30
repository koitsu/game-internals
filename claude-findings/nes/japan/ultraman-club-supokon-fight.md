# Ultraman Club - Supokon Fight! (J)

Ultraman Club - Supokon Fight! (Japan) (Datach).nes

- MD5: 7681e9a71b38637b04b82cb4b8f1191f
- SHA1: 4ee182f34f68f5acb51369aa7d9398749e55b3f1
- SHA256: 3bfe0216c485534c10e9931389e0265e6f27382c2eed3b102cc53434b2920f1b

## Secrets

### Test of the cartridge

Hold **Select** on controller 1 and **Select + Start** on controller 2 while you switch the console on. By the code the game then checks its own memory. It is a test of the makers and gives the player nothing.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 157, 16x16K PRG, no CHR ROM. NMI $C0EB, RESET $C001, IRQ $C26A.

Status: **from code.** Nothing was run.

Buttons: Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Test

At power-on, controller 1 Select and controller 2 Select + Start. In MesenCE (2026-12-26) the buttons were held over a Reset; the screen turned plain white after it.
