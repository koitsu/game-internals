# Lunar Ball (J)

Lunar Ball (Japan).nes

- MD5: 9127498b4eadb33e835e36cc693b340c
- SHA1: 311d08f220925ca039302c86d47535e78dc2d92a
- SHA256: 5f65bee3d2c56410987ebf250842f8927b89f6d0091f649fce6bc14a89abf831

## Secrets

### Another song at "game over"

1. Switch the console on.
2. Press **Reset** exactly **10 times**. Do not switch off.
3. Play until the game is over. Another song plays.

Confirmed in the emulator: the game chooses another song after 10 Resets, but not after 9 or 11. Nobody has listened to it yet.

### A stage skip that is switched off

In the American version, Lunar Pool, you can skip stages with Select after 58 Resets. The stage skip is in this version too, without any Resets, but the makers switched it off in the program. You cannot use it with buttons. In the emulator it worked after we had changed one letter in the game.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $FF20, RESET $E809, IRQ $FF1F.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 0 $CD0B. Held buttons in `$0180` (controller 1) and `$0181` (controller 2); `$0182` and `$0183` are controllers in the expansion port.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: another song at "game over", by pressing Reset 10 times

1. Power on, then press **Reset 10 times**. Do not switch off.
2. Play until the game is over: another song plays.

How it works: the start-up code compares 16 bytes at `$0440` with a fixed text ($E84F). After power-on they do not match and `$5F` becomes 0; on a Reset they match and `$5F` goes up by one ($E85A). $F4F1 plays sound 8 instead of 16 when `$5F` is exactly 10.

Seen in MesenCE: at "game over" the game asks for sound 8 after 10 Resets and for 16 after 9 or 11. I checked the number, not the sound itself.

The American version, Lunar Pool, has the same secret. In its stage skip it asks for `$5F` = 58. Here `$5F` is compared with nothing but 10, and the stage skip has another lock, see below.

### The stage skip

Lunar Pool jumps to the next stage at $F2EF when `$5F` is 58 and Select is held. At the same place, $F2AC, this version compares the program byte $E85F with $4A, and skips the test of Select when they are equal. $E85F is the J of the text JEMINI DAZO!! that the start-up code uses to recognise a Reset, so they always are. With any other letter there, Select alone leads to $F38D, the next stage.

Seen in MesenCE (1 January 2027): with $E85F changed to 0, Select took the game from stage 1 to stage 2 (`$0187`). Without the change it stayed at stage 1.

The sound test of the American version (friction 58) is not in this version: the code at $EB0D there has no counterpart here. The other uses of the buttons are ordinary: Start ($E932, $EA5E and $F51A), the D-pad for stage and friction ($EABE), and aiming ($E340).
