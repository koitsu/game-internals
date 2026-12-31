# Kaettekita! Gunjin Shougi - Nanya Sore! (J)

Kaettekita! Gunjin Shougi - Nanya Sore! (Japan).nes

- MD5: 0f4fab6d681ed893dce253b1b74c7b27
- SHA1: d9a360e215856b97bfb58ba62e3f036867e71ed5
- SHA256: 091a437999349b952a5b39552c132aa4a4b7f4c6d3b41ea6b462192518dbb569

## Secrets

Both are passwords: choose 1PLAY, then つづきから.

### Music test

Password **おんがく**. The game says おんがくのてすともーどだよ. **A** plays the next sound, **B** the one before.

Confirmed: tried in the emulator. The buttons on the screen are from the code.

### The last battle

Password **すしくいねなんやそれ**. The game says ぴんぽーん あってまーす, and you go to the last battle.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FF00, RESET $C000, IRQ $FFC0.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $FE0D. Buttons in `$2A`, `$2B`, `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- おんがく is at bank 0 $9C77, the 15 sounds are at $9C81, the screen is at $9FC8-$9FF4.
- すしくいねなんやそれ is at $A027. $A031 then sets `$3D` = 6 and `$79`-`$7D` = 3.

### Seen in MesenCE

For the test the words were written into the memory of the password screen (`$071A`, cursor `$36` / `$37`) by hand and then ended with the buttons. The game took both.
