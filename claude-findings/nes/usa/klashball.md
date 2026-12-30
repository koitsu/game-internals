# KlashBall (U)

KlashBall (USA).nes

- MD5: dcb02c99fdf225e2cd51324598d70ba8
- SHA1: 48e01e02e21783ed625d17b383ef3e1f3d116260
- SHA256: 090484da6f0d289172dc78c49c986896cddd8e1fde9c9d6caf6010420ba766a2

## Secrets

### Sound tester

You need two controllers.

1. On controller 1, hold **A + B + Start + Down**.
2. On controller 2, hold **B + Right**.
3. Hold exactly these buttons, switch the console on (or press **Reset**) and keep holding until the title picture has stopped moving. That takes about 15 to 20 seconds.

The screen SOUND TESTER appears. Controller 1 changes the digits, controller 2 plays the sound. **A** on controller 2 leaves it.

Confirmed: tried in the emulator.

### A second hidden screen: MAKINOTA SHOW

A small music and sound player with a drawn face.

1. On controller 2 hold **Right**, and nothing else on it.
2. Switch the console on (or press **Reset**) and keep holding for about 25 seconds. MAKINOTA SHOW appears.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $ED83, RESET $C000, IRQ $EE0C.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $ED25. Buttons in `$18`, `$19`, `$16`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound tester

When the title picture has finished moving (`$41` has counted to $F0, bank 2 $B62F), bank 7 $C704 reads both controllers directly and tests `cpx #$D4` (controller 1: A + B + Start + Down) and `cpy #$41` (controller 2: B + Right). A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. Both must match exactly. Then $C2FA selects bank 2 and runs $9062.

In the tester, bank 2 $912E handles controller 1; Select moves to the next digit. `cpy #$80` (controller 2: A) ends it.

### Secret: Right on controller 2

Bank 2 $B632: `cpy #$01` leads to $B82C. Its texts start at bank 2 $B9E9. Not read further.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 1 $B4DE: `lda 18,x; adc #01; cmp #09; bne B4DC; jsr C07C; txa; bne B4E6; lda #14` (Up + Right)

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): the buttons were held from power-on for 1200 frames (20 seconds), then SOUND TESTER with CH 0 and rows of digits was on the screen. After 700 frames it was not there yet. Right on controller 2 on the standing title (frame 1100) did nothing, and $B82C did not run; the time was probably wrong.

Seen in MesenCE (26 December 2026): Right on controller 2, held from power-on, opened a screen with the words MAKINOTA SHOW, MUSIC and SOUND and a drawn face. Its buttons were not tried.
