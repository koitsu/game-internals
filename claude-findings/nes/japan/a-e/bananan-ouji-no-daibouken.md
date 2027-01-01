# Bananan Ouji no Daibouken (J)

Bananan Ouji no Daibouken (Japan).nes

- MD5: 8207cc38159f344905941f8f5b5abe6d
- SHA1: 7fafed3059ccb4166108d83a3f9b638c849612e7
- SHA256: 72262fa2e5664069a00a7303efc5e1e732ee6ba19eaec692af2f38d1b1104544

## Secrets

### The makers' menu

1. Hold **A + Select + Start + Left** on controller 1 and switch the console on.
2. Let go of all buttons **right away**, within about a second. If you hold them longer, the first line of the menu is chosen by itself.
3. A small menu opens. **Up** and **Down** choose a line, **Start** or **A** opens it:

- **ぼうけん** (adventure): stage select, see below.
- **ぱすわあど** (password): the screen on which you enter a password.
- **おんがく** (music): a sound test for music and sound effects, with the name of the composer, しおだのぶゆき. **Up** and **Down** choose the line, **Left** and **Right** the number, **A** plays, **B** stops.
- **ろむのなか** (inside the cartridge): shows the small pictures (tiles) that the cartridge contains.
- **いべんと** (event): EVENT DEBUG, where you choose a story scene (SCENE, and a second number RING). **Left** and **Right** change the number, **Start** plays the scene.

Confirmed: all five lines were opened in the emulator, and one scene was played. The buttons of the sound test come from the code. What RING means is not known.

### Stage select

1. Open the first line, ぼうけん. The screen says OPTION / STAGE and a number.
2. Press **B** once: the number goes back to 00. **Right** raises it, **Left** lowers it. **Start** begins the game there.

Real stages have the numbers 00 to 6C (the digits go from 0 to 9 and then A to F). Higher numbers show a broken picture.

Confirmed: stage 05 was started in the emulator. That 6C is the last one comes from the code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FC5A, RESET $FBB0, IRQ $FF98.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $FDD4. Buttons in `$47`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden screen

On the title screen hold **A + Select + Start + Left** (`$47` = $B2): bank 7 $D1A0 goes to $D1B7, a hidden screen that starts one of several parts from a list ($D1F9). The words SCENE, EVENT and DEBUG stand one after another in bank 4, so this is the makers' debug menu.

Seen in MesenCE (26 December 2026): hold the four buttons **from power-on**; on the finished title they only start the game. A screen OPTION / STAGE opens with a number. Start with number $F1 went to a broken place full of bananas, so not every number is a real stage. How the number is changed safely was not worked out: it was already running while the buttons were held.

### Other places with more than one button

- bank 7 $D199: `lda 47; cmp #B2; beq D1B7; jsr E2C9; lda #00; sta 0427; jsr C441; lda 0535` (A + Select + Start + Left)

### Read again in the code (26 December 2026)

The menu: $D1B7 sets `$68` = 1 and calls bank 4 $A009 = $B3EB, which starts one of six screens by `$68` (table $B3F8). Screen 1 is $B618: the cursor `$58` (0 to 4, Up/Down); Right/Left change `$5A` + `$58` by 1, B sets it to 0; Start or A ends ($B651). Then $D1E9 jumps through the table $D1F9:

| Line | Address | What |
|---|---|---|
| 1 ぼうけん | $D238 | the screen OPTION / STAGE (`$68` = 3, $B874), then the game from that stage |
| 2 ぱすわあど | $D21E | password screen |
| 3 おんがく | $C40D | `$68` = 4, sound test ($BC3C: A $BC63, B $BC73, d-pad $B916) |
| 4 ろむのなか | $C41B | `$68` = 0, BANK NO. and 256 tiles; its buttons were not worked out |
| 5 いべんと | $C3D2 | `$68` = 2, EVENT DEBUG (SCENE, RING); it comes back to the list each time |

Corrected on 31 December 2026: an earlier version of this table, from the code only, had lines 2 to 4 wrong.

The stage screen ($B8D8): the number is `$5A`, taken from `$0101`. $B916 reads the **held** buttons (`$47`) with a pause of 8 frames. Left lowers the number, so while Left was still held from power-on it ran from 00 down to $F1. Start copies it to `$9E` and `$0101` ($B984). `$0101` survives Reset, so the number is still there the next time.

Which numbers are real: the drawing routine at bank 5 $8202 leaves at once when `$9E` is $6D or more, and $E065 treats $6C as the last one. So 00 to $6C, 109 rooms. $FF is a special value ($D230, $D2A7) that leads to $C3EE.

To test: menu, first line, B, Right x5, Start: `$9E` = 5.

Seen in MesenCE (26 December 2026): first line, B, five times Right, Start: `$9E` = 5 and a map with the hero on an island came.

Seen in MesenCE (31 December 2026): $D1B7 runs 5 frames after power-on, so the four buttons are needed only then. Held for 30 frames: the five lines stay, and each was opened. Held for 100 frames or more: the held Start opens line 1 by itself at frame 124, which is why the earlier tests never showed the other lines.

### Passwords

Bank 7 $ECD3 checks the eight bananas (`$04DC`-`$04E3`, each 0 to 3). The first and the fifth hold the sum of the other six. Those six give the place (`$9E`, 21 places from the list at $ED3F), `$EC` (0 to 4) and `$05BC` (0 to 15). There is no special password.
