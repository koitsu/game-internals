# Space Shadow (J)

Space Shadow (Japan).nes

- MD5: 99a6653123dd9c50ed49da152ccc97da
- SHA1: 4f51c7a408c7377f89168e4d1a3ee76c8f5d96d5
- SHA256: f0898602877829bf36f3f6ebc2abd1a8801eeeeef14b5970f321cd40f5524bb4

## Secrets

### Double power after stage 4

The last scene of stage 4 is a dark corridor, and the game waits for **Up** on the gun to go on. Before you press Up, press **Left**, **Right** and **Down** on the gun, one after another, in any order.

The panel at the bottom turns yellow and the next stage begins: you have the power-up that makes your shots count double. With Up alone you go on without it.

## Technical details

Mapper 70, 4x16K PRG, 16x8K CHR. NMI $C195, RESET $C002, IRQ $C000.

Status: **read in the code and tried in MesenCE.** The scene was not reached by playing: the numbers of the stage and the scene were set in memory. That the shots count double is from code only.

The gun is read at bank 3 `$C0C4`, `$C173` and `$DD91`; buttons in `$00`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The scene

- `$30` is the stage (0-4) and `$31` the scene (0-12). Bank 3 `$CBFF` loads the scenes of stage 4 from the table at `$D138`; only its last one has kind 9 (`$0338`), which runs bank 2 `$BA2B`.
- Bank 2 `$BB04`, `$BB11` and `$BB1E`: Left, Right and Down (`$00`) set `$03BA`, `$03BB` and `$03BC` to 1. `$BB2B`: when all three are set, `$031A` = 1 (end of the scene) and `$0375` = `$14`.
- `$0375` = `$14` is also what the pick-up routine at bank 1 `$B1E3` does. While it is not 0, bank 0 `$B9F1` takes 2 from the enemy's energy `$033E` instead of 1.
- `$BB48`-`$BB5B`: Up, after it was let go once, ends the scene.
- MesenCE: with the three buttons `$0375` = `$14`, the panel was yellow and stage 5 started so; with Up alone it was 0 and the panel stayed green.
- The game listens to its own gun in the expansion port. Start on a normal controller did not start the game in our test.
