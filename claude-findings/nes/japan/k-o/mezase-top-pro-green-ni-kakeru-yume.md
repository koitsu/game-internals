# Mezase! Top Pro - Green ni Kakeru Yume (J)

Mezase! Top Pro - Green ni Kakeru Yume (Japan).nes

- MD5: ace2e5961a3b7c0b64c828f5315b4ac9
- SHA1: f33a59b1f515d9dfeafb7c8428e1d59de6876627
- SHA256: 69a16e9406a1b315af5ea4c77afdbeab95245bd0bb650d233f02a2db28cbbff9

## Secrets

All codes need both controllers and are read once, just after power-on. Hold the buttons first, then switch the console on, and keep them held until the picture appears.

### Debug mode

1. Controller 1: hold **Up + B + Select + Start**.
2. Controller 2: hold **A + B**.
3. Switch the console on.

A page with a drawing and the words "でばっぐ もーど" (debug mode) between hearts appears. It warns that your saved data may change, and tells you to reset if you have second thoughts. After about ten seconds the normal title comes.

In a round, press **Start** on the course map before a stroke: hole-in-one. Confirmed: tried in the emulator.

On the course map after you have chosen a club, **Select** counts from 0 to 3 and shows a few small white figures on the map (for example 1A, 1A, F and 3), at another place for another count. They are for the programmers; what they mean was not found out.

### See the ending

1. Controller 1: hold **Down + B**. You can add **Start**, **Select** or both.
2. Controller 2: hold **A + B**.
3. Switch the console on.

The story of the champion plays at once. Confirmed: tried in the emulator. The button that you add changes only the last photo, about 40 seconds after the start:

| Added button | Person in the last photo |
|---|---|
| none | a girl with long hair and a skirt |
| **Start** | a girl with glasses and a sun visor |
| **Select** | a man with a cap |

By the code, Start and Select together give the same photo as Select.

### Erase the saved game

Controller 1: hold **A + B + Select + Start** while you switch the console on. The game destroys the mark by which it recognises its saved data. Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 18, 16x16K PRG, 16x8K CHR. NMI $F800, RESET $FDA0, IRQ $FECA.

Status: **read in the code; tried in MesenCE.**

Buttons: `$F5` pressed, `$F7` / `$F8` held on controllers 1 and 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- $C011 calls 12:$AC17 (runs at $8C17) once after Reset. `$F7` and `$F8` are the held buttons of controllers 1 and 2.
- $AC22: `$F7` AND CF = 44 (B, Down) and `$F8` = C0 (A, B): Select and Start go to `$0578` as 0-3, then $FB10 starts the ending in bank 13. 13:$A076 chooses between $87B7 (0), $8805 (1) and $8853 (2 and 3). If `$6201` is not 0, the four bytes at `$6202` (the player) are used, else four bytes from the ROM.
- $AC5C: `$F7` = 78 (B, Select, Start, Up) and `$F8` = C0: shows the page for 600 frames, then adds 1 to `$718B`, the debug flag.
- `$718B` is tested at $C3A0 and $C3ED (Start = $D1F0, end of the hole), $E100, 1:$96DC and $FAE2 (Select counts `$F4` from 0 to 3).
- $FEA7: `$F7` = F0 clears `$6001`-`$6006`, the start of the mark SAILOR VENUS M.A, before $F546 checks it. $FEC4 then clears `$718B`.

### Seen in MesenCE

Debug code: `$F7` = 78, `$F8` = C0 at $8C22, the page, `$718B` = 01 afterwards; Start on the first tee: "hole-in-one". Ending code with nothing, Start, Select and both: `$0578` = 00, 01, 02 and 03, the trophy and the text every time.

Seen in MesenCE (31 December 2026): the last photo, about 2400 frames after the start of the ending, with `$0578` = 0, 1 and 2. In the debug mode Select counted `$F4`; the figures were seen at 1 and 2.
