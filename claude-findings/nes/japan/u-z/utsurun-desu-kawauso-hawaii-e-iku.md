# Utsurun Desu - Kawauso Hawaii e Iku (J)

Utsurun Desu - Kawauso Hawaii e Iku (Japan).nes

- MD5: da9eb3677851244cd33dc879566a22bb
- SHA1: 6ce0bdc5e6f596ba60db980d28f2f07ec1cbed44
- SHA256: 8896f995c0550a8f75bb8ea429ca81bf8df1747ad5fa5beb7184f02f0da8f04b

## Secrets

The game has three title pages, one after the other: the title, a page with ▶いけないおハワイのこと かんがえちゃ, and a page with ▶かわうそだから、やる!!!. **Start** leads from one to the next, and from the third into the game.

### Stage select, a lot of money and no more harm

1. On the **second** page press **Down 8 times, B 6 times, Left 3 times, Select 9 times, A once**. After a wrong button start again from the beginning.
2. Press **Start**, and **Start** again on the third page.
3. A black screen with a number appears. **B** goes to the next stage (1 to 9), **A** starts.

You begin with 256,005,000 yen instead of 5,000, and enemies cannot hurt you.

Confirmed: tried in the emulator. With one Down too few, the game started normally. With the code the hero stood next to enemies for almost a minute without losing energy; without it he lost two lives in the same time.

### Stage select only

On the **third** page press **A, B, Select and Start in the same moment**. The same black screen appears, but you have the normal 5,000 yen, and enemies hurt you.

Confirmed: tried in the emulator. It works only if all four are pressed at once: Select first, then Start, then A and B started the game normally.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E05D, RESET $E000, IRQ $E158.

Status: **read in the code; confirmed in MesenCE.**

Pad routine: the controllers are read at bank 7 $C18F. Buttons in `$64`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

- First code: bank 5 $BE74 (runs at $9E74), list at $BEB9 in pairs of button and number: `20 08 02 06 40 03 04 09 01 01`. Then `$97` = 1.
- Second code: bank 5 $A06B: `$64` = $0F one frame after Start sets `$CE` = 1. (An older note here said that nothing reads `$CE`. That was wrong.)
- Bank 7 $E2E0: `$97` or `$CE` opens the stage select; the table at $E33C gives the stage `$040C`.
- `$97` alone: bank 7 $E37F adds 1 to `$041D` (the highest byte of the money), and bank 7 $DD5E skips the touch of the enemies.
- `$97` is also read at bank 4 $8BB1 (an extra object when `$0403` is $7A or more and `$0401` = 2) and at bank 6 $846F (an extra line of text). What these show was not found out.

Seen in MesenCE (31 December 2026): with the first code `$97` = 1, two presses of B gave stage 3 (`$040C` = 3), money 0256005000; with 7 times Down `$97` = 0, stage 1 and 5000. 3150 frames without a button: energy full and 3 lives with the code, 1 life without.
- Second code: `$CE` = 1 and stage 3; with the buttons one after the other `$CE` = 0 and a normal start.
