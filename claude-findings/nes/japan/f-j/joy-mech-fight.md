# Joy Mech Fight (J)

Joy Mech Fight (Japan).nes

- MD5: f047abf10d1e72d5fbed7ca9391db10c
- SHA1: 0dc0ab410b7cc0ab39bd46ad493ac77af3c6b8d7
- SHA256: 66883eae2f606865c4e4f665a407343900b3b48e6b8dfb081efec2dc9a0954e4

## Secrets

### Hidden settings menu

1. On the title screen hold **B + Select**.
2. The menu コンフィグ (config) opens. It has these lines:
   - サウンド (sound): the number of a piece of music
   - コウカオン 1 and コウカオン 2 (sound effects): two more numbers
   - データリセット: erases the data
   - オワリ: leaves the menu

**Left** and **Right** change the numbers, so this looks like a sound test. Nobody has listened to it.

Confirmed: tried in the emulator.

### Two robots by chance

1. Go to the menu with the four kinds of game and choose **1P vs COM**, **1P vs 2P** or **COM vs COM**.
2. Hold **A + B + Select** and press **Start** as well. Keep all four held until the fight begins.

You skip the choice of the robots. The game takes two different ones by chance out of all 36, also those that you cannot choose yet. After each fight it takes two new ones.

Confirmed for 1P vs COM and COM vs COM: tried in the emulator. アシュラ and ホウオウ fought, although a new game offers only eight places to choose from. Without the buttons the screen for choosing came. 1P vs 2P and the new robots after each fight come from reading the code.

### Other credits after the ending

1. Finish the game at the hardest of the three levels.
2. After the ending there is a scene with a stage comedy. Hold **A + B + Select + Start** when it ends.
3. The credits now run over a starry sky that flies towards you. Without the buttons the robots are shown one after another.

Confirmed in the emulator. (The ending and the level were set there by hand.)

### An extra move of ボコボコ (Bokoboko)

1. Play the robot ボコボコ.
2. Start its rush: hold the direction towards the other robot and press **B**.
3. During the rush press **A + B + Up**. The robot flies up instead of straight on.

Partly tried: the game accepted the buttons once in the emulator, but we have no clear pictures to compare. The manual may list this move.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $E47C, RESET $E000, IRQ $E58C.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 15 $E736. `$F5` / `$F6` = new buttons of controller 1 / 2, `$F7` / `$F8` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden mode on the title

- On the title screen hold **B + Select**: bank 7 $A4AB leaves the title with the result 2, while the normal ways out give 0 and 1. So there is a third way to start. What it is was not worked out.
- Bank 11 $A45B: **A + B + Up** is an extra move of robot number 9 (`$053F` = 9), ボコボコ. Its moves are in the list at bank 4 $8099, which leads to bank 11 $A3E4. During the rush ($A44B) the three buttons set `$83` = 1 and an upward speed of $FA.
- Bank 14 $8C33-$8C3F: **A + B + Select + Start**, read once, at the end of the last comedy scene of the ending, and only if `$B2` = 2 (the third level). It puts $80 in `$03FC`; $8C5F then shows the starry sky.

Seen in MesenCE (26 December 2026): the ending was started by hand (one jump changed in memory, `$B2` = 2). With the four buttons $8C5F ran and the credits had the starry sky; without them it did not run and the robots were shown. For the move, $A463 ran once with A + B + Up during the rush.

Seen in MesenCE (26 December 2026): on the title screen B + Select opens a hidden settings menu, コンフィグ (config): サウンド (sound), コウカオン 1 and 2 (sound effects), データリセット (erase the data) and オワリ (end). The normal title only offers the game modes. Right raises the number of each line; オワリ goes back to the title.

### Other places with more than one button

- bank 2 $9C91: `lda 77; and #84; cmp #84; bne 9CA1; lda #0C; sta 81; lda #00; sta 86` (A + Down)
- bank 11 $A45B: `lda 77; and #C8; cmp #C8; bne A44A; lda #01; sta 83; ldy #22; lda #FA` (A + B + Up)
- bank 7 $A4AB: `lda F7; and #60; cmp #60; bne A4B6; jmp A513; lda F5; and #90; beq A4BF` (B + Select)
- bank 5 $9A7E: `lda 00,x; cmp BA9A,x; bcs 9A88; inc 00,x; rts; lda #00; sta 00,x; rts`

### Two robots by chance

Bank 15 $F427, after the menu: `$F7` AND $F0 = $F0 (A + B + Select + Start held) sets `$B4` = 1. Then $F475 takes numbers below $24 from $E889 and the table $F73E for `$053F` and `$063F`, instead of the choice at $93FB. Bank 5 $9BF3 also looks for A + B held for 255 pictures, but both ways after it are the same, so it does nothing.

Seen in MesenCE (31 December 2026): 1P vs COM (`$AA` = 1): `$B4` = 1, `$053F` = $23, `$063F` = $16. COM vs COM (`$AA` = 2): $06 and $1B. Control run with Start alone: `$B4` = 0 and the screen for choosing.
