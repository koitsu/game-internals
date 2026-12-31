# Hello Kitty World (J)

Hello Kitty World (Japan).nes

- MD5: 0187914a1e3121bccabe9783a3a776da
- SHA1: c7f744be2e59b9238e6b61fe3f8110b1d96aa77e
- SHA256: caff435cc4f53b31ac1fca72492fb8ae50c5963abd82b8cbefe8b16eb0f8ab63

## Secrets

### Sound test at the very end

1. Finish the game and wait until the names of the makers are over and a still picture stays.
2. Press **A + B + Select + Start** together, all at the same moment. Nothing on the screen changes.
3. **Up** and **Down** change the number (1 to 29), **A** plays it. To leave, press **Reset**.

Partly confirmed: on the last screen (おしまい) the four buttons opened the sound test in the emulator. The game was sent to this screen by hand, and the sounds were not listened to.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C600, RESET $C8A9, IRQ $C8A8.

Status: **from code; run in MesenCE.**

Buttons: `$5C`/`$5E` new, `$5D`/`$5F` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $E742: `$5C` = $F0 ends the endless loop of the last screen; $E748 is the sound test (number up to $1D). $E707 is reached from $C98F after the staff roll. The pad is read about every fourth frame.

Seen in MesenCE (30 December 2026): the first call at $C954 was replaced by `jmp $E707`. The four buttons ended the loop and $E748 ran.
