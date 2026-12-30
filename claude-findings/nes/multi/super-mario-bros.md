# Super Mario Bros. (W)

Super Mario Bros. (World).nes

- MD5: f94bb9bb55f325d9af8a0fff80b9376d
- SHA1: 33d23c2f2cfa4c9efec87f7bc1321ce3ce6c89bd
- SHA256: 0b3d9e1f01ed1668205bab34d6c82b0e281456e137352e4f36a9b2cfa3b66dea

## Secrets

### Continue in the world you died in

1. After a game over wait for the title screen. Do not wait too long: do it before the demo starts.
2. Hold **A** and press **Start**.
3. You begin at the first level of the world you died in.

Confirmed: tried in the emulator.

### Choose the world after finishing the game

1. Finish the game. After the ending in world 8 press **B**.
2. On the title screen each press of **B** now changes the world (1 to 8). Do it before the demo starts.
3. Press **Start**. You begin in that world, in the harder second quest.

Confirmed: tried in the emulator. (The ending was started there by hand.)

Both secrets work with either controller. They still work after you press Reset, but not after you switch off.

## Technical details

Mapper 0, PRG 2 x 16K (bank 0 at $8000, bank 1 at $C000), CHR 8K.

Status: **from code; both secrets were run in MesenCE, with and without Reset.**

Pad routine $8E5C. Pad 1 = `$06FC`, pad 2 = `$06FD` (held buttons).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
Select/Start are dropped while they stay held (`$074A,x`).

### Secret 1: continue from the world you died in

**Hold A and press Start on the title screen after a game over.**

- Game over ($9251) copies the current world `$075F` to `$07FD`.
- Title code at $8247 ORs both pads and accepts exactly `$10` (Start) or `$90` (A+Start).
- $82DD `ASL A` puts the A button in carry. If set, $82E0 loads `$07FD` and $830E stores it as
  the starting world, with the level reset to the first of that world.
- Pads are ORed, so either controller works. Any other button held makes the compare fail.
- With a cold start `$07FD` is 0, so A+Start is an ordinary World 1 start.

### Secret 2: world select after finishing the game

**After the World 8 ending, press B (either pad). On the title screen, B then changes the world.**

- $8461-$849B: once the ending timer `$07A1` runs out in world 8, B sets `$07FC` = 1
  and ends the game.
- Title, $826C: if `$07FC` is set, exactly B (`$40`) steps the world `$076B` through 1-8
  (`AND #$07`) and shows it on screen. Start then begins there.
- `$07FC` is also copied to `$076A` at start ($82F5), which switches on the harder second quest.

The ending normally prompts for this button, so it is hidden only in the sense that it needs a finished game.

### Reset

Not a trigger, but it matters. $8014-$8029: if the six top-score digits at `$07D7` are all below 10
and `$07FF` = `$A5`, RAM is cleared only up to `$07D6`. So `$07FC` and `$07FD` survive Reset:
both secrets still work after pressing Reset, and are lost at power-off.

Seen in MesenCE, the same with and without a Reset in between:

- After a game over in world 4, A + Start begins at 4-1. Start alone begins at 1-1. I set the world number by hand before Mario died.
- After B at the end of world 8, four presses of B on the title screen show world 5, and Start begins at 5-1 in the second quest. I jumped to
  the last step of the ending by changing memory, without playing the game through.
- Press the buttons before the title screen's demo starts. During the demo, Start only brings the title screen back.

### Not covered

In-level secrets (warp zones, blocks and so on) are gameplay, not button codes.
