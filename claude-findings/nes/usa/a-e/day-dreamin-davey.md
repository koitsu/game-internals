# Day Dreamin' Davey (U)

Day Dreamin' Davey (USA).nes

- MD5: 5ac8e8582e3a24a9504e35a9c7daa217
- SHA1: 1f7044c357c622a8c714b5e2454efe865709454d
- SHA256: 6fafc65ce6c8c737938a4400eda0c33b8ae59a59153c83c07a61f011d226f275

## Secrets

No secret that you can use was found. Nothing was tried in the emulator.

There is a hidden list of the makers in the game, SELECT A LEVEL, with a line TOGGLE CHEAT. The game never shows it, so no buttons lead there.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $C009, RESET $BFB0, IRQ $FFDB.

Status: **from code: all places that look at the buttons were read; no secret that can be used was found.** Nothing was run.

Pad routine: the controllers are read at bank 13 $8653, bank 13 $86FA. `$00` = held, `$02` = new. The light gun on port 2 is read at bank 13 $86FA; its trigger also counts as A ($8668).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The hidden list cannot be reached

The list starts with SELECT A LEVEL at bank 12 $94F0. Three entries of the text table at $803C point to it: numbers $15, $26 and $27 (`$0531` holds the number, $ABDB takes 1 off).

Texts are shown by small scripts in bank 12 (table $B462). Only two scripts use one of these numbers: the script at $B7FB (`00 10 80 24 00 16 80 15 00 09 FF`) shows text $15, and the one at $B857 (`00 0E 82 27 00 0F FF`) shows text $27 with a menu of only two choices. $DFF4 starts a script with the event number in `$0F` minus 1, so these are events $21 and $23. I went through everything that writes `$0F`: the fixed numbers in the code, the menu results (bank 13 $860B), the map triggers (bank 14 $8403), the shooting scenes (bank 13 $BAF4) and the table at bank 14 $8BCC. None of them gives $21 or $23. The level list is a leftover.

### Hidden debug menu

Bank 12 $9500 has a menu that a player never sees in a normal game:

LEVEL 1 to LEVEL 5, TOGGLE CHEAT, LEVEL 6, LEVEL 7, CLOUD CITY, HADES, WINTER, DARK LAND.

It is the makers' menu for choosing a level and switching a cheat on. No button combination that leads to it was found by the scan. The section above explains why no way leads to it.

### Words in the program

These words were found as text: CHEAT. They can be part of an ordinary menu; see above.

Read again on 31 December 2026: all places with `$02` are walking, fighting, the bag and the menus. In the shooting contest the light gun works beside the controller (bank 13 $BE2A). Reset looks at no buttons.
