# Yami no Shigotonin Kage (J)

Yami no Shigotonin Kage (Japan).nes

- MD5: 00329e6e52fdf973cee893ab2178f967
- SHA1: 49015e62cf5234a61c9a4654ff0ed7213427fe6d
- SHA256: 883372fc105e0d605eb960ad4ce0b27e9752e6a3b1b9e86498a6e5d2ba541738

## Secrets

### Stage select, more continues and music test

This is the same trick as in the American version, [Shadow of the Ninja](../../usa/p-t/shadow-of-the-ninja.md).

1. Get to the title screen that shows **1PLAYER / 2PLAYERS**.
2. On controller 1 press **A, A, A, A, B, B, B, B, A, B, A, B, A, B, A, B**.
3. Hold the buttons for the place where you want to start:

| Place | Controller 1 | Controller 2 |
|---|---|---|
| 1 (STAGE 1-1) | nothing | nothing |
| 2 | nothing | **B** |
| 3 (STAGE 1-3) | nothing | **A** |
| 4 | nothing | **A + B** |
| 5 | **B** | nothing |
| 6 | **B** | **B** |
| 7 | **B** | **A** |
| 8 | **B** | **A + B** |
| 9 (STAGE 3-2) | **A** | nothing |
| 10 | **A** | **B** |
| 11 | **A** | **A** |
| 12 | **A** | **A + B** |
| 13 | **A + B** | nothing |
| 14 | **A + B** | **B** |
| 15 | **A + B** | **A** |
| music test | **A + B** | **A + B** |

4. To have **9 continues** and not 5, also hold **Down** on controller 2.
5. Press **Start** on controller 1.

Confirmed in the emulator: places 1, 3 and 9, the 9 continues and the screen BGM TEST. The other rows come from the code.

In the American version Down on controller 2 makes you invincible. Here it changes the number of continues.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E12F, RESET $E000, IRQ $E3CF.

Status: **read in the code; tried in MesenCE.**

Buttons: `$06` / `$07` held (controller 1 / 2), `$04` / `$05` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $F765, on the title screen, compares `$06` with the 16 bytes at $F78A and counts in `$43`. When complete `$42` = 8.
- At Start $EBB3 makes a number from A and B of both controllers (`$06`, `$07`) and puts it in `$40`, the stage. Down on controller 2 sets `$44` = 9; it is 5 otherwise.
- `$44` goes down at $D96E. $F7A5 goes back to Reset when it is 0, and $F82C draws it as a digit.

### Seen in MesenCE

A held: STAGE3_2. A + Down on controller 2: STAGE1_3 and `$44` = 9. A + B on both: BGM TEST. Nothing held and no code: STAGE1_1 and `$44` = 5.
