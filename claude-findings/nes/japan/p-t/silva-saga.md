# Silva Saga (J)

Silva Saga (Japan).nes

- MD5: 5fb256cc3cba58cabb2ba49a39dd9fe4
- SHA1: 44337b32ab3452b3b6f0811e7de826f6df3bdc28
- SHA256: 05ead8c0b81ebce6c616a9352a778f661304e7f91efa026d517c62477e886c28

## Secrets

### No random battles

1. Wait for the title screen (PRESS START BUTTON).
2. Press **Left, Left, Right, Right, Up, Down, Up, Down, Select, B** on controller 1. After a wrong button, begin again.
3. The blue background of the title turns violet. Press **Start** and play.

Until you switch off or press Reset, no enemies attack you while you walk. Battles that belong to the story probably still come.

Confirmed: tried in the emulator. To get a battle quickly, the kind of ground was set by hand: without the buttons a monster came after 26 steps, with them none came on the same walk.

### The name ろっくさむ

1. Start a new game and enter the name **ろっくさむ**.
2. In the game you are called **ロックサム**. The game writes this one name in katakana; on the name screen you can choose only hiragana.

Confirmed: tried in the emulator. We know of no other effect.

### Not reachable

A test screen for the sound program (FAMICOM SOUND DEBUGER) is still inside the game, but nothing opens it.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C000, RESET $FBC3, IRQ $C186.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: bank 15 $D9A0 (held `$04` and `$06`, new `$05`); another one for the sound test screen at bank 11 $A523 (`$CE`, `$CF`).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word DEBUG

"FAMICOM SOUND DEBUGER / MMC1 VERSION 1" is a test screen that came with the sound program in bank 8 (start $AE60, screen $ADAA, controls $AB40; it copies the buttons from `$04E5` to `$066D`). Nothing calls it.

### Title sequence

- Bank 15 $C5EC: each new press is turned into the number of its bit and compared with the list at $CBDD, read from its end (`$1A` = 9 down to 0): 01 01 00 00 03 02 03 02 05 06. 0 = Right, 1 = Left, 2 = Down, 3 = Up, 5 = Select, 6 = B. A wrong press sets `$1A` back to 9.
- At the end $C606 writes colour 03 into the background colours (`$0100`...) and $80 into `$01A0`. No other place stores a value there.
- $CD0F runs at each step. With `$01A0` = $80 it jumps over `dec $7E`, the number of steps to the next battle, so $CD1E (which chooses the enemies) is never reached.

### Name

Bank 15 $C9F7: when the first five letters are DB AF B8 BB D1 (ろっくさむ; list at $CA21), they are replaced by 9F AB E7 EA FD from $CA26 (ロックサム). An empty name gets four letters from $CA1D.

### Test notes

Seen in MesenCE (31 December 2026): after the ten presses `$1A` = $FF, `$01A0` = $80 and a violet title; with A instead of B at the end `$1A` = 9 and `$01A0` = 0. A new game and a walk in the first room, with `$84` = 0 and `$38` = $10 set by hand at $CD1E and $CD22 (world map, one kind of ground): without the sequence `dec $7E` ran 26 times and a battle began; with it, it ran 0 times and no battle came. A random battle at its normal place was not reached. The name was entered with the buttons: `$0170` = 9F AB E7 EA FD, and the first person who speaks says ロックサム.
