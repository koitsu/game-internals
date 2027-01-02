# Seiken Psychocalibur - Majuu no Mori Densetsu (J) (disk)

Seiken Psychocalibur - Majuu no Mori Densetsu (Japan).fds

- MD5: 45e4742950dbc12defdda9869cc613c0
- SHA1: e7d0b9187f9ef697f5005d4de3cc58b0e2b91252
- SHA256: 7d66a1792ca36c7ad6de0fd6f9e28c0c621273c8f7000d8d5b4edc23bce2865c

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

The disk system BIOS reads the controllers: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- File 3 $8EB7 and $904B: Select for the pause. $9D76: B uses the thing that you have chosen. $91CD: the question with two answers.
- File 4 $A144: Start opens the page with your things, $A273 to $A2E1 is that page.
- File 4 $AA5A and $ACFF: a counter goes down only while you hold a direction. When it is 0, a helper that you used can be used again. So walking brings it back and standing still does not.
- File 7 $CA57 to $CE91: the saved games and the name. The name is not compared with anything there.
