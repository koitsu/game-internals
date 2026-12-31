# Hydlide 3 - Yami kara no Houmonsha (J)

Hydlide 3 - Yami kara no Houmonsha (Japan).nes

- MD5: 937b48bc01f89e5652c37ccd56906991
- SHA1: b6840a614185f7d0554ea730935bc72ead7cb073
- SHA256: 0c1ca79da880eeee44db44ed6dd34e22de6e182dd12e58703a013f745196764d

## Secrets

### Music room

There is a place in the game where you can listen to all 15 songs, with their names: OUT OF FREEDOM, MYSTERIOUS DIMENSION, CAOS SEPARATER, FAIRYLAND, LIGHT METAL, THE SKYSCRAPER, THEME OF PRODUCTION, DRAGON, GAYZAC, a title with special letters, BATTLE IN THE SPLASH CAVE, BIG MONSTER, MAIN THEME, DISAPPEAR and NEW CREATER. **B** ends it, another button plays the next song.

It only opens after the game has set a certain mark, probably when you have finished the game once.

Not tried yet: this comes from reading the game's code. Where the place is was not found out.

## Technical details

Mapper 19, 16x16K PRG, 16x8K CHR. NMI $DEA6, RESET $FFD0, IRQ $DDC2.

Status: **read in the code.** MesenCE was run, but it did not get past the name screen.

Pad routine: the controllers are read at bank 14 $BB0B. Buttons in `$0103`, `$0100`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Bank 11 $9C5C ($BC5C when it runs) is the screen. `$0300` = the song (0-14), the names are in a table at $9CBE.
- Bank 10 $A508: when the player's place `$058C` is between 68 and 87 and bit 2 of `$0540` is set, `$04ED` = 0D opens it.
- Bank 13 $A003 sets bit 2 of `$0540`.
- The word that the script found is the mark of the RAM (HYDLIDE-3).
