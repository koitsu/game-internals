# Samurai Sword (J) (disk)

Samurai Sword (Japan).fds

- MD5: 10c49f3e6b9cefd4769c52e044aa7692
- SHA1: 80cf0a44aed8545942d9e4f61bcf2c9fe60b1a44
- SHA256: ec0ddaf90f601f9ed166794a742e9558b6d65cb0ac442ed875155d9f1dc4bdaa

## Secrets

### Touch nothing for 8 seconds (not confirmed)

The program has a command for the story that waits until you press no button at all for 8 seconds. Any button starts the 8 seconds again. So there may be a place in the game where you have to put the controller down to go on. We did not find out where it is, and did not try it.

### Left-over code (does not work)

A code of the makers is left over on the disk, but the game never runs it: **A, B twice, Right three times, Left four times, Up five times, Down six times** (21 presses), which put another line of text on a screen that waited for Start. The beginning of this piece of program was overwritten before the disk was made. In the emulator the code did nothing on the opening screens.

## Technical details

Status: **read in the code; the left-over code was tried in MesenCE;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

14:$7E7E: B counts `$07` from 0 to 2 and A counts `$08` from 0 to 5; this belongs to the left-over piece below. 2:$C12A and 2:$C443 look for items.

The left-over code: files ACT.1TBL and ACT.3TBL, $7E0E: `cmp $7F75,y`, counter `y` = `inc $07`, 21 values at $7F75 (80, 40 twice, 01 three times, 02 four times, 08 five times, 04 six times); at the end `$26` / `$27` = $7F95, a text. No jump to it was found, and the bytes in front of it are not code. The screen at $7E70 with two counters is part of the same left-over piece. In MesenCE $7E0E did not run while the buttons were pressed after the opening screens.

### The command that waits

File 2 $C3F2 is number 10 of the commands for the texts (table at $B1C4). It sets `$98` = 60 and `$99` = 8 and hangs $C405 into the program. There any held button (`$F7`) sets both back; when they have run out, $B421 goes on. `$3E` makes $B668 start the time again. Which text uses the command was not found.

### Other uses

Start and Select in the title (file 2 $A20E), A to skip a wait ($B2C1), the menus ($BE40, $BEDC), and Up held, which changes `$52` (file 3 $DA3E). Controller 2 is not used.
