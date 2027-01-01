# The system functions of all Koei games

Part of [README-script.md](README-script.md). A script asks the 6502 code for something (draw, buttons, music, ...) by a number. The numbers are not the same in every game.
This page gives them for all 27 ROM images. The screen, the sound and the way into the functions are explained for Suikoden in [README-6502.md](README-6502.md).

**How sure is this?**

- All functions were read in the code. `koeisysmap.py` compares them with each other, instruction by instruction: most are the same program in many games.
- All functions except 0 were called in MesenCE in all 27 ROM images, from a script of our own (`koeisys.py games`, 31 December 2026): 576 checks, all right. 465 of them compare the picture, the memory or the answer with what the code says. The other 111 only show that the function does its work without stopping the game (or print a value that cannot be known before, such as a random number).
- Seen only in that weaker way: sprite banks (5), split screen, scrolling and the blinking cursor in group D, the blinking cursor in E', sounds in rows (30), and "repeat" in the music of D and E. In Suikoden these were tested closely (`koeisys.py`); in the other games they are the same or nearly the same program.
- From code only: function 0. It is the address of Reset in all 27 images. It was only called in Suikoden.
- Rev 1 images have exactly the same functions as the first versions, and the same numbers.

## Six groups

| Group | Chip | Functions | Games |
|---|---|---|---|
| A | MMC1 | 23 | Zenkoku Ban (J), Nobunaga's Ambition (U) |
| B | MMC1 | 30 (33 in Genghis Khan (U)) | Genghis Khan (J and U), Sangokushi (J), Romance of the Three Kingdoms (U) |
| C | MMC1 | 30 | Famicom Top Management (J) |
| D | MMC5 | 31 (32 in Bandit Kings) | Suikoden (J), Bandit Kings (U), Ishin no Arashi (J), Sengoku Gunyuuden (J), Nobunaga's Ambition II (U), Sangokushi II (J), Romance of the Three Kingdoms II (U) |
| E | MMC5 | 28 | Genchou Hishi (J), Gemfire (U), Royal Blood (J), Bushou Fuuun Roku (J) |
| E' | MMC5 | 27 | Daikoukai Jidai (J), Uncharted Waters (U), L'Empereur (J and U) |

A, B and C have nearly the same list of functions, and so do E and E'. The code of C is not that of A and B, though: it is nearer to D. [README-versions.md](README-versions.md) compares the code. Group D stands between them: it has the random numbers, the swap of colours and the order for scrolling of A, B and C, and the drawing by the NMI of E.

## Groups A, B and C (MMC1)

The screen is switched off for drawing. "Screen" is 0 or 1. Corners are both included.

| No. | What it does | Arguments |
|---|---|---|
| 0 | starts the game again (Reset) | none |
| 1 | copies tiles into picture memory | bank, from, to (picture memory), number of tiles |
| 2 | A, B: nothing. C: is the music still playing | none |
| 3 | one sprite (B, C: $FF for attribute or tile: leave as it is) | number, x, y, attribute, tile |
| 4 | one colour | place, colour |
| 5 | fills a whole screen with a tile | screen, tile |
| **6** | **the buttons of one controller** | 0 or 1 |
| 7 | calls the start of a bank and puts the old bank back | bank |
| 8 | fills the attributes of a whole screen | screen, attribute |
| 9 | A: where a track of sound lies. B: where a song lies. C: starts a song | A: track, bank, address. B: not used, address. C: song |
| 10 | A: 0 all sound off, 1 start the track, 2 is it playing. B: 0 sound off, else start the song. C: repeat on or off | A: track, what. B: on, repeat. C: on |
| 11 | A, B: nothing. C: stops the music | none |
| 12 | fills a window | screen, x1, y1, x2, y2, tile |
| 13 | gives a window one of the 4 sets of colours | screen, x1, y1, x2, y2, set 0-3 |
| 14 | A, B: nothing. C: copies a window to the same place of the other screen | screen, x, y, width, height |
| 15 | nothing | none |
| 16 | copies memory, also from another bank | bank, from, to, number |
| 17 | a random number, 0-32767 (the same calculation as 12 in group D) | none |
| 18 | swaps the two sets of 32 colours | which set (0 or 1) |
| 19 | waits for the next picture | none |
| 20 | draws a window | screen, x1, y1, x2, y2, tiles, bank |
| 21 | A, B: picks the bank of cartridge RAM. C: nothing | 0 or 1 |
| 22 | A, B: copies memory between the two banks of cartridge RAM; the answer is the sum of the bytes. C: nothing | from bank, to bank, address, number |

Only in B and C:

| No. | What it does | Arguments |
|---|---|---|
| 23, 24 | sets the bank; tells which bank is there | bank; none |
| 25 | B: scrolls by itself, 8 dots for each picture, in both directions at once. C: colour bits of `$2001` | B: dots x, dots y, direction x, direction y (0 none, 1 forward, 2 back). C: bits |
| 26 | B: scrolls to a place. C: gives all 32 colours of the other set the same colour | B: x screen, x, y screen, y. C: colour |
| 27 | writes attribute bytes (C: also from the middle of a byte on) | screen, x, y, address, number |
| 28 | B: is the sound silent (1 = yes). C: nothing | none |
| 29 | B: waits until the scrolling of 25 is done. C: nothing | none |
| 30, 31, 32 | only Genghis Khan (U): a blinking picture of 4 x 4 sprites: place, on, off | x, y, first of the 16 sprites (the tile is always 2) |

- 22 stops for good if the script's stack has run down to `$02xx`, because it needs the memory there.
- The MMC1 games have 16K of cartridge RAM in two banks (A, B) or 8K (C). That is why 21 and 22 are empty in C.

## Group D (MMC5)

The table of Suikoden in [README-script.md](README-script.md) is right for the whole group, with these differences:

| No. | Difference |
|---|---|
| 8, 24 | only in speed: how many rows are written in one picture |
| 15 | Suikoden, Bandit Kings, Ishin no Arashi: both controllers together. The other four: one controller, argument 0 or 1 |
| 30 | Suikoden, Bandit Kings, Ishin no Arashi, Sengoku Gunyuuden: three rows, on the MMC5's two sound channels and the noise channel. Nobunaga's Ambition II: three rows, on the NES's own channels, and the music waits. Sangokushi II: two rows. **Romance of the Three Kingdoms II: another function, a sound effect by its number, as 26 in group E** |
| 31 | only Bandit Kings: reads picture memory (as 16 in group E) |

- 16 and 17 are left over from group B: they are its 25 and 29, the scrolling that runs by itself (the same program, instruction by instruction). In group D the NMI no longer has the part that does the scrolling.
  So after 16 nothing takes the order, and 17 would wait for ever.

## Groups E and E' (MMC5)

| E | E' | What it does | Arguments |
|---|---|---|---|
| 0 | 0 | starts the game again (Reset) | none |
| 1 | 1 | name tables, mode of the extra memory, size of the sprites | values for `$5105` and `$5104`; 0: 8 x 16, 1: 8 x 8 |
| 2, 3, 4 | 2, 3, 4 | as in group D: call a bank, set a bank, which bank | |
| 5 | 5 | the 8 banks of sprite pictures | address of 8 numbers |
| 6 | 6 | several colours at once | address, first place, number |
| 7 | 7 | fills a whole screen | screen, tile, attribute |
| 8 | 8 | fills a window | x, y, width, height, tile, attribute |
| 9 | 9 | draws a window | x, y, width, height, tiles, attributes, bank |
| 10 | 10 | reads a window back | as 9 |
| 11 | 11 | tile and colour of the fill mode | tile, colour |
| 12 | 12 | hides sprites | first, how many |
| 13 | 13 | copies sprites (4 bytes each) | address, first, how many; E also: add to x, add to y |
| 14 | - | moves a sprite | number, x, y |
| 15 | 14 | blinking group of 4 sprites | E: on, address of 16 bytes, first sprite. E': as 25 in group D |
| 16 | 15 | reads picture memory | from, to, number |
| **17** | **16** | **the buttons of one controller** | 0 or 1 |
| 18 | 17 | waits | number of pictures |
| 19 | 18 | scrolls | x (0-511), y (256 = the second screen) |
| 20, 21 | 19, 20 | split screen: scroll, set up (22 and 23 in group D) | as there |
| 22 | 21 | starts a song | number |
| 23 | 22 | repeat on or off (L'Empereur (U): only while music plays) | on |
| 24 | 23 | stops the music | none |
| 25 | 24 | is the music still playing | none |
| 26 | 25 | sound effect on two tracks | number |
| 27 | 26 | E: a 6502 program that runs in every picture. E': leaves the order, but nothing runs it | on, address |

- 27 is used by 12 places in Gemfire and 12 in Royal Blood, and by none in Genchou Hishi and Bushou Fuuun Roku.
- In E' the part that would run the program is still in the ROM, right behind the `rti` of the IRQ (`$FF3F` in Uncharted Waters), but nothing calls it.
  The test agrees: in E a program of ours ran once in each picture, in E' it never ran.
- There is no function for random numbers in E and E'.

## What else came out

- **Drawing a window (MMC5, groups D, E, E')**: address 0 for the tiles or for the attributes means "leave them as they are". The bank number only counts for lists at `$A000` and above; a list at `$8000`-`$9FFF` comes from the bank of the routine that runs, whatever number is given (Daikoukai gives another one, and it does not matter).
- **The mistake in "scroll" is old.** In group D (18) the screen number for y ends up in the bit for x, so the second screen below cannot be reached. Group B (26) has the same mistake (from code). In groups E and E' it is repaired: there both bits are set (tested).
- **Buttons:** groups A, B and C read only the first data line of each controller port. Groups E and E' also read the second one and add it, so a controller in the Famicom's expansion port counts as well.
- **The way in:** scripts of groups A and B come through the vector for IRQ and BRK (`$FFFE`). The other games use an address of their own (`$FFDE`), or the vector at `$FFF8` (Suikoden, Bandit Kings, Sengoku Gunyuuden, Nobunaga's Ambition II).
- **Top Management plays its music in the IRQ**, not in the NMI: its IRQ vector ($C87E) leads to the sound program in bank $0E.

## Scripts

- `koeisysmap.py` : all functions of all games in groups of the same program; with the beginning of a ROM name the addresses and how often they are used; with `dis N` the 6502 code.
- `koeisys.py games` : the tests. `all` takes the Rev 1 images too, `-v` prints every check. It takes a few seconds and puts the saved games back. Without `games` it tests Suikoden in depth as well.
