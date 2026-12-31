# Super Mario Bros. (J) (disk)

Super Mario Bros. (Japan).fds

- MD5: 293303fe565de2333bc1e4115d38fa3f
- SHA1: 383ad8e3890a95de9595f0a6087648f51177da13
- SHA256: 56ba4c39fd7f9628bffac4c6ee0d5364f86de36d27c904ffc70f0abc97ae0d3a

## Secrets

### Continue in the world you died in

1. After a game over wait for the title screen. Do not wait too long: do it before the demo starts.
2. Hold **A** and press **Start**.
3. You begin at the first level of the world you died in.

Confirmed: tried in the emulator. (The world was set there by hand.)

### Choose the world after finishing the game

1. Finish the game. After the ending in world 8 press **B**.
2. On the title screen each press of **B** now changes the world (1 to 8).
3. Press **Start**. You begin in that world, in the harder second quest.

Not tried yet in this version: the same code is in the game, and it works on the cartridge.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **from code, compared with the American version, and run in MesenCE.**

Pad routine: the controllers are read at file 0 $6E73. Buttons in `$06FC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 2: title $624D (pads `$06FC`/`$06FD` together must be $10 or $90), $62E3 with A held `$07FD` becomes the world; $6272 with `$07FC` set B changes the world. The same as the [cartridge](../../multi/super-mario-bros.md) (12 of 13 places found).

Seen in MesenCE (26 December 2026): with `$07FD` = 4 set by hand, A + Start began in WORLD 5-1.
