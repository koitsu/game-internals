# Hikaru Genji - Roller Panic (J) (disk)

Hikaru Genji - Roller Panic (Japan).fds

- MD5: 30efca05341e65ff0a6af7514a4da591
- SHA1: 261c2291a685d38222786b1c8104d13a11a4c0da
- SHA256: 4c0005ff4c6c01f2af2d741b778dd28f98aa964f1d152a35a282e761076e5c52

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the disk system BIOS reads the controllers. New buttons in `$F5`, held ones in `$F7`. Controller 2 (`$F6`, `$F8`) is never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Every use is ordinary: the title and its two lines (file 2 $9E62 to $9EFF), Up to go into a house (file 2 $7FCA), Select to open and close the page with the commands (file 10 $A083 and $A099), its menus (file 10 $B39C to $B7DF), and entering the names (file 11 $A7E6 to $ACBC). Held directions repeat in the names (`$D5`, file 2 $6BA6).

File 10 $B838 and $A2B7 compare the house and the choice with the next step of the story (`$0567` to `$0569`, `$0501`). That is the normal game. The names are not compared with any fixed word.
