# Airwolf (J)

Airwolf (Japan) (Kyugo).nes

- MD5: 9e5d600ed540750ce0dbaa7099eedd9c
- SHA1: 52b63b099a720989ecd31c4535374c9389eebce6
- SHA256: c39ccb2ce8bac1e8ad2d52e00726ca4ec79a8808d0cee479fd2d08e3cd48ab35

## Secrets

### Mission select

1. On the title screen press on **controller 2**: **Up, Down, Left, Right, A, B, A, B**.
2. Press **Start** on controller 1.
3. After the screen before the mission a menu STAGE SELECT opens with STAGE 1 to STAGE 6. **Up** and **Down** choose, **A** starts.

Confirmed: tried in the emulator.

### Sound test

1. On the title screen enter the same code on **controller 2**.
2. Hold exactly **A + B** on controller 1 and press **Start** on it.
3. The screen SOUND TEST opens with BGM and EFFECT. **Select** changes the line, **Up** and **Down** the number, **A** plays. **Start** leaves, and the game begins again from the start.

Confirmed: tried in the emulator.

### Invincible

1. Start a game and go through the talk of the general with **Start**. Wait for the picture with the helicopter on its landing place.
2. Hold **A on controller 2** and keep it down.
3. On controller 1 press **Up, Left, Down, Right, Down, Left, Up, Right**.
4. Press **Select** on controller 1 to go on. Nothing should hit you now.

Press nothing else on controller 1 before or in between.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C09E, RESET $FFD8, IRQ $C09D.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C219. held `$09` (pad 1) / `$0C` (pad 2), new `$0A` / `$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Different game from the American one.

### Secret 1: a code on the title screen

On the title screen press **Up, Down, Left, Right, A, B, A, B**, then **Start** (bank 6 $8084, table $80A1).
The game then takes another way after the opening: `$32` bit 1 is set, and $8BA3 goes to scene 3 instead of scene 4. From code only I cannot say what the difference looks like.

**If you hold A+B when you press Start** (exactly A+B+Start), you get a **hidden screen** instead ($809C: scene $0B, $A05E). Start leaves it and restarts the game.

The presses are kept in a ring of eight, so enter the code right after the title appears, or after a number of other presses that is a multiple of 8.

### Secret 2: a code before the mission

On the screen before the mission ($8B60), **hold A on controller 2** and press on controller 1:

**Up, Left, Down, Right, Down, Left, Up, Right**

($8BB3 records, $8BCF compares with $8BE3.) It sets bit 3 of `$32`, which goes into the helicopter's state `$B9` at every start ($E29A). $E933 returns early while that bit
is set, and that looks like the hit check, so this is probably **invincibility**. Not tested. Do not hold Select while entering it.

### Reset

No reset trick.

### Read again in the code (26 December 2026)

**The controllers were mixed up.** The pad routine $C204 does controller 1 (X = 0) and controller 2 (X = 1): held in `$0B` and `$0C`, new presses in `$09` and `$0A`. So `$09` = new, controller 1; `$0A` = **new, controller 2**; `$0B` = **held, controller 1**; `$0C` = held, controller 2.

- Title: $80A9 writes down `$0A`, so the code is entered on **controller 2**. The loop ends with a new Start on controller 1 (`$09` & $10). $8084 compares, and $8091 looks at `$0B` = $D0: A + B + Start held on controller 1. This is why the code on controller 1 did nothing.
- The list begins at place 0 when the title begins ($D32F clears `$044C` on).
- $809C: scene $0B = $A05E. Its text ($A1F6) is SOUND TEST, BGM 00, EFFECT 01 (letters: A = $DB, 0 = $F5). `$AA` = line, `$AB` = music number, 0 to $10. Start: `jmp $C000`.
- `$32` = 2: after the screen before the mission $8BA9 goes to scene 3 = $9F1D. Its text ($9FD7) is STAGE SELECT, STAGE 1 to STAGE 6. Up/Down change `$AA` (0 to 5), A writes `$AA` x 2 to `$34` (the number of the mission) and goes to scene 4 = $8FD5.
- Second code: $8BB3 writes down new presses of controller 1 (`$09`) while A is held on controller 2 (`$0C` bit 7). The list is also cleared when the screen begins ($8B7C). The loop ends with Select or by itself when `$B9` gets bit 7. $E933 is called for every enemy and shot (13 places in bank 0); with bit 3 of `$B9` it always answers "no hit" ($E939: `and #$E8`).

To test: title, code on controller 2, Start on controller 1: `$32` = 2. With A + B held on controller 1: scene `$33` = $0B. Before the mission, second code: bit 3 of `$32` = 1 after Select, then bit 3 of `$B9` in play.

Seen in MesenCE (26 December 2026): code on controller 2, A + B held and Start on controller 1: `$33` = $0B and the screen SOUND TEST, BGM 00, EFFECT 01.

Seen in MesenCE (26 December 2026): code on controller 2, Start on controller 1 (`$32` = 2), then Start and A through the talk of the general and the picture of the helicopter: the menu STAGE SELECT with STAGE 1 to STAGE 6 came. No stage was started from it.

Seen in MesenCE (26 December 2026): the code on the picture with the helicopter ($8B60), then Select: `$32` = $08 and in play `$B9` = $18. After 4,900 frames without steering the game still had 2 helicopters. Without the code all were lost in the same time and CONTINUE / END came. During the talk of the general the code did nothing.
