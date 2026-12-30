# Ikari (J)

Ikari (Japan).nes

- MD5: ccae41c5d5088a7dbc47a6047761eed5
- SHA1: 1d77d71910822f10f4664d92dd8de67488d8e57b
- SHA256: 5b46fa05bd484ff8952e87b20f251d0865dab9f343603e2687f7a96933443102

## Secrets

### Stage select

1. Wait until the lines 1 PLAYER / 2 PLAYERS are on the title screen.
2. Press these 32 buttons:
   - **Up, Down, A, A, B, Left, Right, A,**
   - **B, Up, A, Down, Right, Right, Left, B,**
   - **Up, Left, A, Right, B, Left, Right, A,**
   - **Left, Up, A, Down, A, Right, Left, B**
3. Press **Start**. After the helicopter scene a black screen shows AREA 1.
4. **A** raises the number, **B** lowers it. There are four areas. **Start** begins.

After one wrong button the code does not work until the title screen comes again.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0C6, RESET $C008, IRQ $61E3.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C28B. `$43`, `$45`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a code with 32 buttons

On the title screen, where you choose 1 or 2 players, enter:

**Up, Down, A, A, B, Left, Right, A, B, Up, A, Down, Right, Right, Left, B, Up, Left, A, Right, B, Left, Right, A, Left, Up, A, Down, A, Right, Left, B**

(bank 7 $C552, table $C60D). `$66` counts the correct presses, and $D000 asks whether it has reached 32. One wrong press blocks the code until the title screen comes again.

**What you get: a stage select.** When the game starts, a number appears: **A** raises it, **B** lowers it, 0 to 3, and **Start** begins in that area (`$06FC`, $CFF7-$D07B).

Seen in MesenCE (26 December 2026): after the code and Start the helicopter scene plays, then a black screen says **AREA 1**. A raises it; Start on AREA 3 began in another area with grey blocks and barrels. Without the code the game starts in the jungle as usual. Wait until the 1 PLAYER / 2 PLAYERS lines are on the screen before you enter the code.
