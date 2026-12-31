# Bananan Ouji no Daibouken (J)

Bananan Ouji no Daibouken (Japan).nes

- MD5: 8207cc38159f344905941f8f5b5abe6d
- SHA1: 7fafed3059ccb4166108d83a3f9b638c849612e7
- SHA256: 72262fa2e5664069a00a7303efc5e1e732ee6ba19eaec692af2f38d1b1104544

## Secrets

### Debug menu with stage select

1. Hold **A + Select + Start + Left** on controller 1 and switch the console on. Keep holding until the menu appears, then let go of all buttons.
2. A menu with five lines opens. **Up** and **Down** choose a line, **Start** or **A** opens it.
3. The first line opens the screen OPTION / STAGE with a number. Press **B** once: the number goes back to 00.
4. **Right** raises the number, **Left** lowers it. **Start** begins the game there.

Real stages have the numbers 00 to 6C (the digits go from 0 to 9 and then A to F). Higher numbers show a broken picture.

Confirmed: the menu was opened in the emulator. The numbers come from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FC5A, RESET $FBB0, IRQ $FF98.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $FDD4. Buttons in `$47`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden screen

On the title screen hold **A + Select + Start + Left** (`$47` = $B2): bank 7 $D1A0 goes to $D1B7, a hidden screen that starts one of several parts from a list ($D1F9). The words SCENE, EVENT and DEBUG stand one after another in bank 4, so this is the makers' debug menu.

Seen in MesenCE (26 December 2026): hold the four buttons **from power-on**; on the finished title they only start the game. A screen OPTION / STAGE opens with a number. Start with number $F1 went to a broken place full of bananas, so not every number is a real stage. How the number is changed safely was not worked out: it was already running while the buttons were held.

### Other places with more than one button

- bank 7 $D199: `lda 47; cmp #B2; beq D1B7; jsr E2C9; lda #00; sta 0427; jsr C441; lda 0535` (A + Select + Start + Left)

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; see above.

### Read again in the code (26 December 2026)

The menu: $D1B7 sets `$68` = 1 and calls bank 4 $A009 = $B3EB, which starts one of six screens by `$68` (table $B3F8). Screen 1 is $B618: the cursor `$58` (0 to 4, Up/Down); Right/Left change `$5A` + `$58` by 1, B sets it to 0; Start or A ends ($B651). Then $D1E9 jumps through the table $D1F9:

| Line | Address | What |
|---|---|---|
| 1 | $D238 | the screen OPTION / STAGE (`$68` = 3, $B874), then the game from that stage |
| 2 | $D21E | the game after screen $12 of bank 3 |
| 3 | $C40D | `$68` = 4 |
| 4 | $C41B | `$68` = 0, a screen with the names of the makers (PROGRAM BY ... KAWAMOTO, text at $B601) |
| 5 | $C3D2 | `$68` = 2, a list of scenes; it comes back to the list each time |

The stage screen ($B8D8): the number is `$5A`, taken from `$0101`. $B916 reads the **held** buttons (`$47`) with a pause of 8 frames. Left lowers the number, so while Left was still held from power-on it ran from 00 down to $F1. Start copies it to `$9E` and `$0101` ($B984). `$0101` survives Reset, so the number is still there the next time.

Which numbers are real: the drawing routine at bank 5 $8202 leaves at once when `$9E` is $6D or more, and $E065 treats $6C as the last one. So 00 to $6C, 109 rooms. $FF is a special value ($D230, $D2A7) that leads to $C3EE.

To test: menu, first line, B, Right x5, Start: `$9E` = 5.

Seen in MesenCE (26 December 2026): first line, B, five times Right, Start: `$9E` = 5 and a map with the hero on an island came.
