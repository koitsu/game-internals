# Bokosuka Wars (J)

Bokosuka Wars (Japan).nes

- MD5: 475b158da1827b1aaff41e89f0db7916
- SHA1: 70ed35e325eb8b587ce72b485dce07fec21458c6
- SHA256: 8228b0a6613aa49dcc62bb0e448d061469a29504c159259f0ae02ce2c049b132

## Secrets

### A strong army

1. Hold exactly **Select + Start** on **controller 2** while you switch the console on or press **Reset**.
2. Make a loud noise in the microphone for about 3 seconds, almost without a pause. The title screen comes after it.

Your 50 soldiers begin promoted and with nearly the highest strength. It lasts until you finish the game or press Reset.

The normal controller 2 of the Famicom has a microphone but no Select and Start. You need a second controller in the expansion port as well.

Confirmed: tried in the emulator. The king had 320 instead of 220. The noise has to be there about four fifths of the time; with noise for half of the time nothing happened. How easy that is with a real microphone is not known.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8C66, RESET $8000, IRQ $FC17.

Status: **from code; the whole code was run in MesenCE.**

Buttons: controller 1 and 2 at the start of the program. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

$8033 `cmp #$0C`; $803A-$804F counts the microphone in 256 samples and wants 200 or more; `$14` = $FF. $E8E0 then gives the first 50 units other values. $83A9 clears it after the ending.

The count `$2E` is one byte. It must end between 200 and 255: noise in all 256 samples makes it wrap to 0 and fails. The 256 samples take about 178 frames.

### Emulator notes

Select + Start held on controller 2 through a Reset, nothing set in RAM. The microphone bit ($4016 bit 2) was simulated:

| Noise in | `$2E` | Result |
|---|---|---|
| 9 of 10 reads | $E6 | `$14` = $FF, $E8E4 runs, 320 at the bottom |
| 1 of 2 reads | $80 | nothing, `$14` = 0 |
| all reads | 0 | nothing, 220 |

With the buttons on a simulated controller in the expansion port (bit 1 of $4017) and noise in 9 of 10 reads, `$14` was $FF too.
