# Lunar Pool (U)

Lunar Pool (USA).nes

- MD5: d70a1a8627e52dc2ccd5141a5526c5a5
- SHA1: ff9560a863cda4298ffea40a73acad32282b132a
- SHA256: 50f3a4f77aa2b9c02523f2082e1552713d830d55b2ecf9135da9893a988a7385

## Secrets

### Stage skip: press Reset 58 times

1. Switch the console on and wait for the title screen.
2. Press **Reset exactly 58 times**. Let the title screen appear each time, and do not switch off.
3. Start a game.
4. While the balls are rolling, press **Select** on controller 1. The game goes to the next stage at once.

With one Reset too many it no longer works. Switch off and begin again.

Confirmed: tried in the emulator.

### Sound test

1. On the screen after the title, where you set the stage and the friction, set the friction to **58** with **Left** and **Right**.
2. Set the stage to a number from **1 to 16** with **Up** and **Down**. This is the number of the sound.
3. Press **A** to play it and **B** to stop it.

Confirmed: tried in the emulator.

### Another song at Game Over: press Reset 10 times

1. Switch the console on and press **Reset exactly 10 times**, letting the title screen appear each time.
2. Play. The game over screen uses another piece of music.

Confirmed in the emulator: the game asks for another sound. Nobody listened to it.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $FF65, RESET $E80C, IRQ $FF64.

Status: **from code; both Reset secrets and the sound test were run in MesenCE.**

Pad routine: $CD0E. `$0180` / `$0181` controllers 1 and 2, `$0182` / `$0183` expansion port pads.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: stage skip, by pressing Reset 58 times

1. Switch the console on and wait for the title screen.
2. Press **Reset 58 times**, letting the title screen appear each time. Do not switch off.
3. Start a game as usual.
4. During play, while the balls are being moved, press **Select** on controller 1. The game goes to the next stage at once.

How it works: the reset code compares a 16-byte signature at `$0440` ($E852). After power-on it does not match, so the
high scores are set up and `$5F` is set to 0. On a Reset it matches, so the scores are kept and `$5F` goes up by one ($E85D). Nothing
else writes to `$5F`. The game loop at $F2EF asks for exactly $3A (58) and Select held, then jumps to $F3D2, the code that advances
to the next stage. After stage 60 it wraps to 1.

It must be exactly 58. A 59th Reset switches it off again; going round again would take another 255.

Seen in MesenCE: after 58 Resets, holding Select while the balls roll goes from stage 1 to stage 2. After 57 or 59 Resets it does nothing.

### Secret: another song at "game over", by pressing Reset 10 times

The same counter is read once more at $F536. If it is exactly 10, the game over screen plays sound number 8 instead of 16.

Seen in MesenCE: the game asks for sound 8 after 10 Resets and for 16 after 9 or 11. I checked the number, not the sound itself.

### Secret: sound test on the settings screen

On the screen after the title, where you set the stage and the friction:

1. Set the friction (Left / Right) to **58**.
2. Set the stage (Up / Down) to a number from **1 to 16**.
3. Press **A** to play the sound with that number, **B** to stop it.

Seen in MesenCE, with friction 58: at stages 1, 5, 8 and 16, A stops the music and asks for the sound with that number, and B stops it. At stage 17, and
with friction 57 at stage 1, the buttons do nothing. I checked the numbers and that 8 and 16 play notes, but did not listen.

Code: $EB0D to $EB4D. No resets are needed.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $E930, $F637, $F55F | Start | leave the title, result and game over screens |
| $EA61 | Start, Select | begin, change the number of players |
| $EAC1 | D-pad | stage and friction |
| $E343 | A, B, D-pad | aim and shoot |

### Reset

See above. High scores survive Reset.
