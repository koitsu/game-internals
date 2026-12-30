# Karnov (J)

Karnov (Japan) (Rev 1).nes

- MD5: 95406de452d59a879d2074341fb408a4
- SHA1: 932aac8c6878c8e7b20142e2274e22583df5a483
- SHA256: 41107f43537926e0ad9b47878c385838ae9f93c945d90438ec8ab0daecc6ff8b

Karnov (Japan).nes

- MD5: 0de066c2d8e6ee80cb66db404e03e06c
- SHA1: 05f1957ce55766b637bffdc352babd476e988c6e
- SHA256: 35dc8db31f150aa3beb4aae9b9e8241d0c23aab6826b527ebb2504c4a95a58b5

## Secrets

### Stage select

1. On the title screen hold exactly **A + B + Select + Right** on controller 1.
2. Press **A** on controller 2, once for each stage you want to go up (up to 8 times).
3. Press **Start**.

Confirmed: tried in the emulator.

### Continue

1. Wait for the game over screen, where an old man speaks to you.
2. Hold **Select + Start** for about a second.
3. After his answer you begin again in the stage where you lost.

It works 2 times in a game. The third time he answers too, but then the game starts over from the title. This one was not found in the American version.

Confirmed: tried in the emulator.

### Lose a life

Useful only if you are stuck.

1. In the game press **A + B** on controller 2.

Confirmed: tried in the emulator.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $C1DB, RESET $C000, IRQ $C200.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C0E9. `$21`/`$22` new, `$1B`/`$1C` held.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: stage select

**On the title:**

1. **Hold exactly A+B+Select+Right on controller 1** ($D16E).
2. **Press A on controller 2** up to 8 times, once for each stage (`$43`).
3. Press Start.

### Secret: continue

**On the game over screen hold Select+Start** ($E041). It works up to 2 times (`$0722`). I did not find this one in the
American version.

### Secret: lose a life

**In the game press A+B on controller 2** ($D742). It takes a life, useful only if you are stuck.

### Version: PRG0

Same result: all 39 uses of the button variables are the same.

Seen in MesenCE (26 December 2026): three presses of A on controller 2 set `$61` = 3 and the game began at stage 4.

Seen in MesenCE (26 December 2026): Rev 1. A+B on controller 2 in stage 1 took a life at once. After three of them the game over screen came. Select+Start there raised `$0722` by 1; the game went on in stage 3, which had been chosen with the stage select (`$43` = 2). Without the buttons the title came and the next game began in stage 1. With `$0722` = 2 at the start of the game over screen the answer came (`$0722` = 3), but then the opening and the title. That 2 was written by hand.
