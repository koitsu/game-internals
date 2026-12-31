# Highway Star (J)

Highway Star (Japan) (Famicom 3D System).nes

- MD5: 64e3cb9b6c0ee1d095948423a5bdddec
- SHA1: fe67ab2e621cef0fb889c4cceb86a482e27d380d
- SHA256: 10d959634397ef11af360782e15b31a8980cab866683fe01da10895a3d6b4972

## Secrets

### Choose the course

1. Press nothing on the title until the demo drives (after about 40 seconds).
2. During the demo press **B** once for the second course, twice for the third, and so on, up to 7 times for the eighth.
3. Hold **Up + Right** and press **Start**.

Confirmed: tried in the emulator.

### See the ending

Wait for the demo as above. During the demo press **B** at least **60** times, then hold **Up + Right** and press **Start**.

Confirmed: tried in the emulator.

### Go on at the last course

After you have lost, wait until the demo drives again. Hold **A** and press **Start**. You begin at the course you reached last.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FF38, RESET $FE89, IRQ $FF5E.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 4 $A8F6, bank 5 $A0ED. Buttons in `$2E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Start at a later course

On the title screen hold **Up + Right** in the first second (`$34` below $3C; wrong, see below): bank 7 $CECA then takes a number 0 to 7 from the timer `$34` and writes it to `$E5` and `$FA` before the game starts. So you begin with a more or less random course number or music.

### Other places with more than one button

- bank 7 $C52F: `lda 2E; and #88; cmp #88; bne C55D; lda 62; beq C55D; lda #30; sta 6B` (A + Up)
- bank 7 $CECA: `lda 2E; and #09; cmp #09; bne CEDE; lda 34; cmp #3C; bcs CEE1; and #07` (Up + Right)

### Read again in the code (26 December 2026)

**`$34` is not a timer.** Bank 7 $CF97 adds 1 to it for every press of **B** on the title. That is why an earlier try with Up + Right alone showed nothing: without B the number is 0, the first course.

At Start (`$32` new) bank 7 $CECA looks at the held buttons `$2E`: with Up + Right `$E5` = `$FA` = `$34` mod 8, or, when `$34` is 60 ($3C) or more, `$E5` = 8, which leads to the ending. With A held `$E5` keeps the value of the last game.

To test: title, B three times, Up + Right held, Start: `$E5` = `$FA` = 3.

Seen in MesenCE (26 December 2026): the check at $CECA runs only while `$E3` is not 0, that is in the demo; on the first title and on the car choice B is not counted (`$34` stayed 0). In the demo: B three times gave `$E5` = 3 and COURSE 4 RUINS OF ATHENS, seven times COURSE 8 LAST SEASIDE RUNNING, no B COURSE 1. B 62 times: `$E5` = 8 and the ending with CONGRATULATIONS and SEE YOU AGAIN.

Seen in MesenCE (26 December 2026): course 4 chosen, the car stood still until the time was up; `$E3` was 1 again after about a minute. A + Start: `$E5` = 3 and COURSE 4. Start alone: `$E5` = 0 and COURSE 1.
