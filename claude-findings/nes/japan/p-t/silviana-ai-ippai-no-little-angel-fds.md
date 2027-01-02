# Silviana - Ai Ippai no Little Angel (J) (disk)

Silviana - Ai Ippai no Little Angel (Japan).fds

- MD5: f104eaa45b9d4ead606c293222ca65a4
- SHA1: f3ef5b8229f5d33ef59b3065ead3834dff2ffc64
- SHA256: 0c3d4c8fc552335a93a5a874b94df622ebd9b047e7e8c40021f09bfe2fb1bdd7

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

The disk system BIOS reads the controllers: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- File 8 $D8BB: Up, Down and A on the title.
- File 8 $A261: Start for the pause. $A276: Select opens the page with your things, $B351 to $B3E8 is that page.
- File 8 $B7DF: the menu with four lines; A chooses and B goes back.
- File 8 $D3F7: A while you walk, to talk and to look.
- File 3 $61BD: Start ends a text early, if `$050A` allows it.
