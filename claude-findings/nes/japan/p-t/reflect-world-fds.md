# Reflect World (J) (disk)

Reflect World (Japan).fds

- MD5: 872378473ca3778d2597f6a39f16d2dc
- SHA1: 3fe868c8f17644da61e495ead3fdfa759fdd482c
- SHA256: b79600b7288abd1a7e069d6fbc43c3cf6a62f1433da3dbb7974af167b9440a39

## Secrets

### Name HIMAMURA: the most money

1. Save a game with a hero named **HIMAMURA**.
2. Die in one certain late area of the game (you get there by one of the ways out of a town; it is probably one of the last areas).
3. GAME OVER comes and the picture fades. During this time hold **Up**, then **Down**, then **Left**, then **Right**, each for about one second. Then let go. Do not press Start yet.
4. When PRESS START is there, hold **A + B + Select** and press **Start**.

Your saved game is loaded, and your GOLD is 4294967295, the maximum. **Select** shows it on the STATUS screen.

Confirmed: tried in the emulator. The area, the name and the death were set by hand; the way to that area was not played.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; tests in MesenCE are noted below.** Besides the part below, the calls of the button service that we found were read; the rest of the game was not read line by line. No other secret was found.

Pad routine: file EP, $CA60 (service number $31). It gives the held buttons in A and the new ones in X; `$93` keeps the held ones. Both controllers count, controller 2 without Select and Start.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret name: HIMAMURA

A saved game with the name **HIMAMURA** (file 4 $977F, table $97A4) sets the four-byte number `$051C`-`$051F` to its maximum. Two conditions come with it: `$32` must be 5 or more and `$0511` must be $73, so it works only at one point of the game. The number is added to and compared at $8AA5 and $8D28, like money or a score.

### Read again: file 4 $9740

The program waits for Start (service $9303 with number .31: A = held buttons, X = new ones; X must be $10). It copies the slot from `$6010` to `$0500`. Then four things must be true: `$32` is 5 or more, the held buttons are exactly $F0 (A + B + Select + Start), the name at `$0500` is HIMAMURA, and `$30` = $73. `$30` is the value of `$0511` **before** loading, so it comes from the game that was in the memory. `$0511` is written only at file 2 $C8E8. $8D19 subtracts from the number, $8AA5 adds to it, as with money.

Still open: what makes `$0511` = $73 and `$32` = 5.

To test: before loading `$0511` = $73 and `$32` = 5 or more; hold A + B + Select, press Start: `$051C`-`$051F` = $FF.

### Read again: the GAME OVER screen

- The program at $9300 is the GAME OVER screen, not a menu for loading. It is entered from the field ($C3F8) and from a fight ($7531). Start loads the saved game.
- `$32` counts a second code: $9578 looks at the held buttons ten times during the fade, every 48 frames, and compares them with $95AC `08 04 02 01 00` = Up, Down, Left, Right, nothing. A wrong button does not set it back.
- `$0511` is the number of the map. $73 is reached by way out $14 of a town ($C7F6) or from map $81.
- $97CA prints `$051C`-`$051F` after the word GOLD.

Seen in MesenCE (26 December 2026): new game, in the field. Name HIMAMURA written into the save (`$6010`), `$0511` = $73, and the game over started by hand ($C42C = $E1). `$32` went 1, 2, 3, 4, 5. A + B + Select + Start: $9790 ran and `$051C`-`$051F` were all $FF; a new game has $64 (100). The screen was black at PRESS START and after loading, probably because of the forced game over. Not tried without the buttons.

Seen in MesenCE (26 December 2026): the black picture of the earlier test came from the test itself: the change at $C42C that forces the game over was still there after loading and started the next one. With the old byte ($BD) put back, the field came after loading and Select showed STATUS, PLAYER HIMAMURA, GOLD 4294967295. The same with Start alone: GOLD 100. The disk stayed on side B; with side A the loading stopped with ERR.07.

### The calls of the button service

Correction: `$0513` is not a button variable, as we wrote here before. The button service never writes it.

- File WL: $800D waits for Start; $958D, $974A and $9775 belong to GAME OVER (see above).
- File GM: $C3BD gives the directions and the new buttons for the field, $B2C5 waits for Start in the pause.
- File BP: $7587 does the same for the fights, $7541 waits for Start in the pause.

Only GAME OVER tests a combination of buttons.
