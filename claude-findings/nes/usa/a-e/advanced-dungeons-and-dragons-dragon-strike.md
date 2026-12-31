# Advanced Dungeons & Dragons - Dragon Strike (U)

Advanced Dungeons & Dragons - DragonStrike (USA).nes

- MD5: 0cb2acfd3b7d6c8daab5bc25fd6714fe
- SHA1: 3080e471a96dd362ebd30778e438086284776706
- SHA256: 4a8c02762289dc35275e6922f7c7825ea4e748676503b9915af736fb0a6adb4d

## Secrets

### Play the game in Japanese

The whole Japanese game is on this American cartridge.

1. Switch the console on and wait for the **second** screen (AN OFFICIAL ADVANCED DUNGEONS & DRAGONS VIDEO GAME). You have about 8.5 seconds there.
2. Press **Up, Right, Down, Left, Up, Up, Down, Down, Up, Down, Left, Right**.
3. The game restarts by itself and is now in Japanese.

Enter the code again to go back to English. After a wrong button simply start the code again. The language stays after Reset; only switching off brings English back.

Confirmed: tried in the emulator.

### Sound test

1. Switch the console on.
2. On the **first** screen (the DRAGONSTRIKE logo with two dragons) press **Up, Down, Left, Right**.
3. The SOUND TEST opens, with 12 songs and 16 sound effects:
   - **Up**, **Down** or **Select**: change between SONG and SFX
   - **Left** and **Right**: change the number
   - **A**: play
   - **B**: go to the next number and play it
   - **Start**: leave

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $FE05, RESET $FE98, IRQ $FE98.

Status: **from code; both codes were run in MesenCE.**

Pad routine: the controllers are read at bank 15 $FD75. raw `$2F`/`$30`, new `$29`/`$2A`, held `$2B`/`$2D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

$FD92 gives the new presses of the current controller; at power-on that is controller 1.

### Secret 1: the game in Japanese

On the **second screen after power-on** (AN OFFICIAL ADVANCED DUNGEONS & DRAGONS VIDEO GAME) press:

**Up, Right, Down, Left, Up, Up, Down, Down, Up, Down, Left, Right**

The program restarts by itself and is now **in Japanese**: the mission briefings and the other texts are the Japanese ones, which are complete on this American cartridge.
Enter the code again to go back to English.

- $9DC0 (bank 14) compares each new press with the table at $9B73 (10 80 20 40 10 10 20 20 10 20 40 80) and counts in `$05`. A wrong button sets the count
  back to 0, so you can simply start again.
- When all 12 are right, $9DEB changes `$0601` from 0 to 1 or back and jumps to the reset routine at $FE98.
- $F302 picks the program bank from `$0601`: 0 gives 8K banks $1C/$1D (English, "YOUR FIRST MISSION IS TO ENGAGE THREE WHITE DRAGON SCOUTS."), 1 gives $1A/$1B, the same
  program with Japanese text and letters. Drawn with the letters in the cartridge's graphics, its first briefing begins きみのさいしょのしめいは、 ホワイト・ドラゴンの...
  ("Your first mission is ... white dragon").
- You have about 8.5 seconds: 60 + 194 + 254 frames ($9D42-$9D57). A, B and Start end the screen.
- **The choice survives Reset.** The program writes "DAVID" to `$0500-$0504`; if that is still there, Reset leaves `$0601` alone ($FEC9). Only power-off brings English back.

Seen in MesenCE: after the code the game restarts, and the menus are in Japanese (スタート, パスワード, ドラゴンをえらんでください). The second screen then says PONY CANYON, INC.
instead of FCI/PONY CANYON, INC. It was still so after Reset. With the last button wrong the game stayed in English. Entering the code a second time, on the second screen of the Japanese game, brought English back.

### Secret 2: sound test

On the **first screen after power-on** press:

**Up, Down, Left, Right**

This opens a screen headed **SOUND TEST**, with one line for the songs (12) and one for the sound effects (16).

| Button | What it does |
|---|---|
| Up, Down, Select | change between the SONG and SFX lines |
| Left, Right | change the number |
| A | play it |
| B | go to the next number and play it |
| Start | leave (the program restarts) |

- $9D95 compares the presses with the table at $9B6F (10 20 40 80). $8D04 opens the sound test at $8D0C when all four are right.
- A wrong button only sets the count back to 0. A, B or Start skip the screen. The Japanese program has the same code ($9BFC, $8DB7 in bank 13).

Seen in MesenCE: the first screen is the DRAGONSTRIKE logo with the two dragons. The sound test opened, the song line shows names such as THE EBONY DRAGON, the effect line
shows numbers, and Start went back to the logo. I could not listen to the sounds.

### Other checks

| Where | Buttons | What they do |
|---|---|---|
| in play ($F5B3) | Start | pause |
| demo ($9A0E, bank 2) | A, B or Start | end the demo |

There are four demos. Their number is in `$0600` and also survives Reset, so the next one is shown each time.

### Reset

See "DAVID" above: Reset keeps the language and the number of the next demo. Reset itself unlocks nothing.
