# Bokosuka Wars (J)

Bokosuka Wars (Japan).nes

- MD5: 475b158da1827b1aaff41e89f0db7916
- SHA1: 70ed35e325eb8b587ce72b485dce07fec21458c6
- SHA256: 8228b0a6613aa49dcc62bb0e448d061469a29504c159259f0ae02ce2c049b132

## Secrets

### A strong army

1. Hold exactly **Select + Start** on **controller 2** while you switch the console on or press **Reset**.
2. Make a noise in the microphone for about 3 seconds.

Your 50 soldiers begin promoted and with nearly the highest strength. It lasts until you finish the game or press Reset.

The normal controller 2 of the Famicom has a microphone but no Select and Start. You need a second controller in the expansion port as well.

Partly confirmed: with the setting put into memory by hand, the king had 320 instead of 220 in the emulator. The buttons and the noise come from reading the code.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8C66, RESET $8000, IRQ $FC17.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: controller 1 and 2 at the start of the program. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

$8033 `cmp #$0C`; $803A-$804F counts the microphone in 256 samples and wants 200 or more; `$14` = $FF. $E8E0 then gives the first 50 units other values. $83A9 clears it after the ending.

Seen in MesenCE: `$14` = $FF at the title gave 320.
