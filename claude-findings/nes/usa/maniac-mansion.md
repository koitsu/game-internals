# Maniac Mansion (U)

Maniac Mansion (USA).nes

- MD5: 413d65133fe0ccc98a552d95761b45b8
- SHA1: a421c563742f5f33bcf922b065ad5ed3d969977a
- SHA256: e59f95a80497779b861daa26e1b890929fd2f9939e78003898d9bff3ea3f6db2

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

Safe combinations and other codes inside the story belong to normal play and are not covered here.

## Technical details

Mapper 1, 16x16K PRG, CHR RAM, battery RAM. NMI $E362, RESET $D799.

Status: **from code, not yet run.**

Pad routines: $FB68 in the game (`$02` / `$03` controllers 1 and 2, held) and $9EAB in bank 0 for the opening screens.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

The game is a script interpreter. The pad reaches it in only three ways, and I followed each:

1. The D-pad moves the cursor (bank 0 $9495).
2. A on either controller is the "click" (`$710E`, read at bank 0 $914B).
3. B, Select and Start are handed to the scripts as a "key" number: $40, $20 and $10 ($F7B1). B is the key that skips a cutscene.
   The others go to one script, at bank 10 $A05D.

That script asks for these keys:

| Key | Effect |
|---|---|
| $20 (Select) | changes the current command |
| $10 (Start) | the save and load screen, or the message that Meteor allows no saving |
| $08 | restart the game |
| $0D | sets script variable $22 |

The last two are left over from the computer version. The console only ever sends combinations of $40, $20 and $10, so they cannot be reached.

Safe combinations and other codes inside the story belong to normal play and are not covered here.

### Reset

RAM is cleared and no button is read.
