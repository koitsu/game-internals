# Gozonji - Yaji Kita Chin Douchuu (J)

Gozonji - Yaji Kita Chin Douchuu (Japan).nes

- MD5: bdd15fac92d789d8ec59a6484e90db5b
- SHA1: 7c5e655ffcbe3e4b265d75a575afca79cd9f56ad
- SHA256: 514bbef0bd9d74a86e488c220e6d296367aa031cc0451227047b02578243896e

## Secrets

### Fast texts

Press **Select** on controller 1. From now on the texts appear about four times as fast. Press it again to go back. It works at any time, also before a text begins, and the game does not show that it is on.

You can also hold any button except **A** while a text appears. Then only this text is fast.

Confirmed in the emulator. We do not know if the manual tells about it.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $CC5F, RESET $FFF3, IRQ $CC38.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 15 $D0A6; bank 7 holds the same program again. Held buttons in `$06`, new ones in `$08`. Controller 2 is read into `$07` and `$09`, but never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Fast texts

Bank 15 $CCED, in every picture: a new Select changes `$44` between 0 and 1. $E301, for each letter: if `$44` is 0 and no button except A is held (`$06` and $7F), the game waits three pictures more; one picture is always waited ($E314).

Seen in MesenCE (1 January 2027), the same text for 40, 80 and 120 pictures: normal 2, 17 and 31 steps, not finished; Select pressed once before it (`$44` = 1) 27 and 36, finished; B held 10 and 36, finished.

The same test at $E619 reads `and $7F` instead of `and #$7F`, a mistake of the makers, so there only `$44` counts for sure.

The other uses are walking, the menus ($D3DF) and Start, which ends the waiting at $DAF9. Reset looks at no buttons.
