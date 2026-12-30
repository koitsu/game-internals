# Kick Challenger - Air Foot - Yasai no Kuni no Ashi Senshi (J) (disk)

Kick Challenger - Air Foot - Yasai no Kuni no Ashi Senshi (Japan).fds

- MD5: 9d98e570ee44a676755971e3ed907bbc
- SHA1: 73d42c954cb1b87c03d9d3ad47f983e00fcf5379
- SHA256: 8122a4e531e8091458ff551bc711ab55783faa74c8158b67fdaee0ae9950b378

## Secrets

### Stage select

1. On the title screen, hold **A + B** and press **Start**. The words STAGE SELECT appear.
2. Choose stage 1, 2 or 3 with **Right** and **Left**.
3. Press **A**. Then turn the disk to side B as usual.

Confirmed: tried in the emulator.

### Power-up or shortcut in the pause

1. Press **Start** to pause.
2. Press **Select, A, A, A, Up**. After a wrong button, begin again with Select.
3. The game goes on by itself, and the last step decides what you get:
   - **Keep Up held** until the game goes on: you are powered up.
   - **Let go of all buttons at once**: you go straight to the end of the stage, where the boss waits.

Confirmed: tried in the emulator.

## Technical details

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at $92AE. Buttons: `$3E` held, `$83` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Stage select

Bank 7 $A00B: `$3E` and #$03 = $03 (A + B held) when the game starts, just after Start on the title. $A107 draws the menu; `$89` = 0 to 2. Seen: with `$89` = 2 stage 3 starts. The same code can also run again later ($8DFA); a forced try with A + B held did not bring the menu.

### Pause code

$9DE4: every new press in the pause is compared with the list at $9E33: 04 01 01 01 10. After the fifth, $9E0E looks at the held buttons `$3E`:

- any button held: `$2A` = 3 and `$41` = 3
- none: `$2F`, `$30`, `$2D`, `$2E` = 0, the position in the stage

Seen: with Up held `$2A` = 3 and `$41` = 3, and the position stays. With Up released the position goes from $1070 to 0 and the large spider of stage 1 appears.
