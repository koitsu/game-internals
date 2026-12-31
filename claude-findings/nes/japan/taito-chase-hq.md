# Taito Chase H.Q. (J)

Taito Chase H.Q. (Japan).nes

- MD5: 83bdf48633038fbf631600a9eab032c7
- SHA1: 3e79c57af5045bcb5b1d499f7e678ed6a8935cbd
- SHA256: c66b675d30d9f81f3678d1170898c0c7292ea5bcd693741568991649e3c07206

## Secrets

### Stage select

1. On the title screen hold exactly **A + B + Start + Down**, then let go. The words PUSH START BUTTON go away, and a number with two digits stands where the score is.
2. **A** changes the right digit (1 to 7), **B** the left digit (1 to 3).
3. **Start** goes back to the title with these numbers. Press **Start** again to begin.

Confirmed in the emulator: the numbers changed, and the game began with other radio messages and another car. Which numbers belong to which stage was not worked out.

### Leftover: sound test

A second code, exactly **A + B + Start**, belongs to a sound test, but it is switched off in this version.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C713, RESET $FFE0, IRQ $C7EC.

Status: **read in the code; tried in MesenCE.**

`$20` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 6 $A000, called from the title: `$20` is compared with the list at $A02C (D4, D0). $D4 goes to $A02E, where `$3F` and `$40` are chosen; $D0 goes to $A09E, the sound test with names from $9A90. The byte $EBDE says if both are looked at; it is 0, so only $D4 counts. `$40` becomes the stage number `$1D` at bank 7 $E3D5.

### Test notes

With A twice and with B twice the digits changed on the screen; the radio then showed channels 162 and 138 instead of 143.
