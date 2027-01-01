# Koei's engine: the 6502 side

This is not a list of secrets. [README-script.md](README-script.md) explains the script language; this page is about the 6502 code below it: Reset, NMI, screen, banks and sound.

**All addresses are those of Suikoden - Tenmei no Chikai (J)**, bank 15, unless something else is named. Other games have the same parts at other addresses, and older games have other ones. Their system functions are in [README-system.md](README-system.md); [README-versions.md](README-versions.md) says how much of this code each game has and what is different.

**How sure is this?** Everything was read in the code. Lines marked (E) were also tried in MesenCE on 31 December 2026, with `koeisys.py`: it starts a script of our own in place of the game and calls the real routines.

## Reset ($F500)

1. Banks: cartridge RAM bank 5 at $6000, ROM banks 0 and 1 at $8000 and $A000, bank 30 at $C000. The last bank is always at $E000. ($FE, $E0, $E1: the top bit means ROM.)
2. MMC5: sprite and background pictures in pieces of 1K, cartridge RAM writable, extra sound and split screen off, all name tables on the first one, extra memory in mode 1 (bank and colour for each tile). The ROM mode `$5100` and the last bank `$5117` are never written: the game trusts the MMC5's state after power-on.
3. Waits two pictures, then sets all colours to black, all sprites to y = $F8 (below the screen), the script stack to $05FF, and clears sound, screen jobs and cursor.
4. The random number starts at 04 D2 04 D2 (1234 twice; the other two bytes are whatever is in the memory).
5. Turns the NMI on and jumps to $E000, `jmp $E0E0`: the first script routine.

## NMI ($F62D), once per picture

The order is:

1. NMI off, sprites from $0600.
2. Colours, when `$72` is not 0.
3. Check of the script stack (see OVERFLOW).
4. One piece of a screen job: write to the name table ($F6CF), read it ($F74E), read the extra memory ($F810).
5. Both controllers into `$6E` and `$6F`. They are read once only, without a second look.
6. The counter in the random number ($F8B7), until the first button.
7. The blinking cursor ($F861).
8. Music ($FE5E), with banks 28 and 29 at $8000 and $A000 for that time.
9. The part of a screen job that writes the extra memory ($F7A8). It waits until the picture is being drawn, because the MMC5 takes these writes only then.
10. Clears `$7E` (function 14 waits for that), NMI on again.

There is no IRQ: its handler is only an `RTI`.

### OVERFLOW (E)

If the script stack has sunk below $0200 (it lies from $05FF down), the next NMI puts the word **OVERFLOW** in the middle of the screen with 8 sprites and stops the game for good ($F677, text at $F6BF). The text is readable on screens where the sprite pictures have letters, such as the menu at the start; on the KOEI logo it is invisible. We forced it by setting `$03` to 1. Whether it can happen in normal play was not looked at.

18 ROM images have this text, all with the MMC5. In 15 of them the NMI makes the check, and the game stops (E, 1 January 2027, `koeiversions.py test`). In Sengoku Gunyuuden (both versions) and Nobunaga's Ambition II the check is in the ROM but nothing calls it: these games go on. The 9 others have neither text nor check: both Genghis Khan (J and U), Famicom Top Management, Zenkoku Ban (two versions), Nobunaga's Ambition, Romance of the Three Kingdoms, and Sangokushi (two versions).

## The way into the system functions

A script calls $EE39. It copies 22 bytes of arguments to `$50`-`$65` (`$50` = number, `$52`, `$54`, ... = arguments), pushes a return address and the flags, and jumps through the vector at $FFF8 to $F8D6, as if an interrupt had come. There a table ($F900) gives the function; the answer comes back in `$66`-`$67`. All 31 functions do what the table in README-script.md says (E). Function 0 really starts the game again, and after function 16 a call of 17 hangs the game. 6502 code uses the same way with the number in A ($F344 and $EE59).

## The screen

Functions 6, 7, 8 and 24 do not draw themselves. They leave a job in memory and wait until the NMI has finished it:

| Address | Meaning |
|---|---|
| `$0713` | what to do: 1 write tiles, 2 write attributes, 4 read tiles, 8 read attributes, $80 always the same value |
| `$0714`, `$0716`, `$0717` | width; rows still to do (tiles, attributes) |
| `$0715` | rows per picture: 4 up to 7 tiles wide, 3 from 8, 2 from 16 |
| `$0718`, `$0719` | tile and attribute for filling |
| `$A7`, `$A9` | where tiles and attributes come from or go to |
| `$AB`, `$AD` | place in the name table and in the extra memory ($5C00) |

- A whole screen takes 15 pictures (E).
- Every tile has its own attribute byte: 2 bits of colour and 6 bits of picture bank. The ordinary attribute table is not used (E).
- Functions 8 and 24 with address 0 for tiles or attributes leave that half out (E).
- x from 32 on means the second screen. In Suikoden both lie on the same memory, unless function 1 changes that (E).
- Colours: 32 at `$AF`, and a second set at `$CF`, all black at the start, that function 13 swaps in. `$7D` says which set is showing. Function 10 always changes the first set, also while the second one is showing; the new colour is then seen only after swapping back (E).
- Function 5 sets the 8 picture banks of 1K for the sprites. The bank numbers are those of the MMC5, 0 to 127 in this game (E).
- Function 18 has a mistake: bit 1 of its fourth argument, the y screen, ends up in the bit for the x screen (E). Suikoden only calls it with 0 there.
- The cursor of function 25 is switched on or off every 10 pictures (E). Its four sprites are top left, top right, bottom left, bottom right.

### The split screen (functions 22 and 23) (E)

The MMC5 can show another picture in the left or right part of the screen. Its tiles are the bytes of the extra memory, the same bytes that are the attributes of the other part.

- Side 0: the part from the left edge to the given column. Side 1: from the given column to the right edge.
- The part has its own picture bank and does not move when function 18 scrolls the rest.
- Function 22 moves it by rows of tiles: direction 1 moves the picture up, -1 down, and after 30 rows it begins again. Suikoden does not use it.

The game uses the split screen once, in the scene with the 108 stars (PRG offset $014C0, probably the ending): a mountain stands still on the left 15 columns, and the names, such as 天魁星 宋江, scroll up on the right. We saw it by calling this routine directly, not by playing up to it.

## Banks

- `$070C`-`$070F` remember what is in the windows $6000, $8000, $A000 and $C000. Banks are 8K.
- Calls into another bank: **$C118** (window, bank, routine, up to 7 arguments). It notes the old bank, sets the new one, copies the arguments, calls, and puts the old bank back.
- Function 2 calls the first address of another bank; this is how whole parts of the game are started.
- Most of the game sits at $8000, and large pieces are called in at $A000: in Suikoden 410 calls go to bank $F0 and 214 to bank $E2.

## Helper routines in 6502

Arguments are in the order in which the script gives them, the first is pushed last.

| Address | What it does |
|---|---|
| $C003 | looks up a kanji by its Shift-JIS code in a sorted list at $A004 (bank $F1, 10 bytes each, 457 entries; the number is at `$79B0`) and copies the 8 bytes that belong to it: four tiles of 2 bytes, tile number and picture bank. Zeros if it is not there. (code, where to) (E) |
| $C118 | calls a routine in another bank, see above (E: the game runs on it) |
| $C169 | place of a byte in the 11 bytes at `$7238`, or 255. Only for this game (E) |
| $DC77 | fills memory (where, how many, value) (E) |
| $DC9A, $DCC1 | copies a text, adds a text to another (where, text) (E) |
| $DCF5 | length of a text (E) |
| $DD18 | small letter to capital (E) |
| $E3B9 | square root, whole number; 0 for negative numbers (E) |
| $F29F, $F2A3 | the smaller and the larger of two numbers without sign (E) |
| $F2D6 | copies from another bank (window, bank, from, to, how many) (E) |

These are the only 6502 routines in the last two banks that scripts call. Everything else in them is script.

At $F356 there is a list of 30 words for people in Shift-JIS, such as 寵臣, 高官, 好漢, 漁師, and at $F436 four animals: 虎, 狼, 熊, 豹. So this game keeps kanji as Shift-JIS text.

## Random numbers (function 12) (E)

A 48 bit number in `$98`-`$9D`, highest byte first: new = -(old OR 1) x $E0900E0187C5. The answer is its top 15 bits. In the test the first three numbers were exactly the calculated ones. Until the first button, every picture adds 2 to each of the two 16 bit halves `$98`/`$99` and `$9A`/`$9B`. So how long you wait at the start decides what follows.

## Sound

Three independent things:

- **Music** uses the NES's own channels: two pulse waves, the triangle and the noise.
- **Effects** of function 30 use the MMC5's two extra pulse waves and the noise, so the music goes on. Each row is a list of 3 bytes (volume, pitch low, pitch high with the length), ended by 0; the rows are for extra pulse 1, extra pulse 2 and the noise. Every row goes on to its next sound as soon as the last one has run out, and the function returns only when all three are through: the game stands still for that time, but the music plays on (E). Suikoden has only two effects: a beep (DF 42 00) and a strike on the noise (1F 0C 00).
- Function 26 starts a song, 27 switches the repeat on or off, 28 stops, 29 tells if something is playing (E). With the repeat on, a song begins again when it has ended; when it is switched off, the song still plays to its end.

### Music data (banks 28 and 29)

`koeimusic.py` reads it. Check: all 20 songs of Suikoden decode from the first to the last byte with no gap, and the tracks of most songs have the same length.

- **Songs** start at $8500. Each has 5 words: the distance to the next song, and the distances from the start of the song to its 4 tracks.
- **Instruments** start at $A700, 32 bytes each: byte 0 = shape of the wave; byte 1 = how it dies away (0-7); bytes 2 and 3 = start and end of the part that repeats; from byte 4 on one byte per picture: low half = volume, high half = change of pitch (-8 to 7).

| Byte in a track | Meaning |
|---|---|
| $00-$5F | note with the same length as the one before (noise: $00-$3F choose the instrument, $40-$5F strike it, with a length as below) |
| $60-$7F | rest; the low 5 bits are the length |
| $80-$D4 | note, followed by a length byte |
| $D5-$E4 | volume -15 to 0 |
| $E5 N | instrument N |
| $E6 N | how long the last quiet tail of a note goes on |
| $E7 | segno (mark) |
| $E8, $E9 | play again from the mark; from the beginning (D.S., D.C.) |
| $EA | on the second time through: go on after the $E8 or $E9 (coda) |
| $EC | start of a repeat |
| $ED | repeat |
| $EE-$F4 | repeat 1 to 7 more times |
| $F5-$F8 | endings 1 to 4 |
| $FE | end, but only on the second time through (Fine) |
| $FF | end |
| $EB, $F9-$FD | nothing |

- Note number 0 is C of 65 Hz, each step is a semitone; 9 is the lowest one that exists (A, 110 Hz). The triangle sounds an octave lower.
- Length: 1-31 stand for 1 2 3 4 5 6 7 8 9 10 12 14 15 16 18 20 21 24 28 30 32 36 40 42 48 56 60 64 72 80 96 pictures; 0 means that the next byte is the length.
- The top 3 bits of a length byte say when the key is let go: 0-5 that many pictures early, 6 after a quarter of the time, 7 not at all (tied to the next note).

The program of the driver is byte for byte the same in Suikoden, Bandit Kings and Ishin no Arashi, and starts the same way in Sengoku Gunyuuden, Nobunaga's Ambition II and Sangokushi II. In these nine ROM images (with the Rev 1 versions) all songs decode without a gap. Top Management has nearly the same driver (98%), in bank $0E. The other MMC5 games have a newer version, with a part for sound effects in front; see [README-versions.md](README-versions.md#the-music-program-four-versions).

## Memory

| Address | Use |
|---|---|
| `$00`-`$13` | script machine and its calculations |
| `$50`-`$69` | arguments, answer and address of a system function |
| `$6E`, `$6F` | buttons of controllers 1 and 2 |
| `$70`, `$71` | what was written to `$2000` and `$2001` |
| `$72`, `$7D` | colours have changed; which set of colours |
| `$7E` | waiting for the next picture |
| `$92`-`$96` | music driver |
| `$98`-`$9E` | random number; a button was pressed |
| `$A7`-`$AE` | addresses of a screen job |
| `$AF`-`$EE` | the two sets of colours |
| `$0200`-`$05FF` | script stack |
| `$0600`-`$06FF` | sprites |
| `$0708`-`$070B` | scrolling |
| `$070C`-`$070F` | banks |
| `$0713`-`$0719` | screen job |
| `$071A`-`$072D` | cursor |
| `$072E` | the script stack has run over |
| `$072F`-`$07B3` | music: 4 tracks of 4 bytes in each table |
