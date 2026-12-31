# Guardic Gaiden (J)

Guardic Gaiden (Japan).nes

- MD5: dd630ba10118e3390023f07c63325173
- SHA1: 3c0e6a844e1890ea79bd824fff30d3e84a770719
- SHA256: 6a24597b85919c472f842d944a4ab51bab9462cc6c55045fa4aa24160b246d7c

## Secrets

### Sound test

1. Hold exactly **A + B** when the title screen appears.
2. SOUND TEST and a number appear on the title screen:
   - **Left** and **Right**: choose a number
   - **Down**: play
   - **Up**: stop

To leave it, press **Reset**.

Confirmed: tried in the emulator.

### Play only the shooting stages

1. On the password screen enter **えいえるじい** ("ei, eru, jii", the English letters A, L, G). Leave the other places empty.
2. The game starts in space at AREA 0.

This is the same mode as the password TGL in the American game, The Guardian Legend.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $DC75, RESET $FEDE, IRQ $DCF3.

Status: **from code; the password and the sound test were run in MesenCE.**

Pad routine: the controllers are read at bank 7 $D632. `$F5`/`$F6` new, `$F7`/`$F8` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of The Guardian Legend.

### Secret: sound test

**Hold exactly A+B when the title screen appears** (bank 0 $8304).

The game opens a screen with the words **SOUND TEST** (bank 5 $8CFE):

- Left and Right: choose a number, 1-$47
- Down: play
- Up: stop

There is no way out except Reset.

Seen in MesenCE: SOUND TEST and the number appear on the title screen itself.

### Secret: only the shooting stages

**Enter this password: えいえるじい** ("ei, eru, jii", the English letters A, L, G). Leave the other places empty.

Bank 3 $84FD compares the first eight places with 03 01 03 25 2E 01 00 00. The last two are 0, which is both "empty" and あ. If they
match, bit 1 of `$30` is set. That is the same mode as the password TGL in the American game.

Seen in MesenCE: the password is accepted, bit 1 of `$30` is set, and the game starts in space at AREA 0.
