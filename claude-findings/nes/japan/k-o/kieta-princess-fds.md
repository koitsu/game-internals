# Kieta Princess (J) (disk)

Kieta Princess (Japan).fds

- MD5: 07d6bf1266db5de287f3a8c0168321af
- SHA1: 38148d65001c9784b7ce6b59348e1bf9ddc3fff1
- SHA256: 528e089ea7510966c3f4a8511d9aaf30ae79eeb5374a12deac789d4f10cfb896

## Secrets

None confirmed. The button tests were read in the code.

The game listens to the microphone at one place, in the second of its groups of scenes: for one second it waits for a noise, and the scene goes on in another way if it hears one. What you see then is still open. The start of the game was run in the emulator, but the scene was not found.

## Technical details

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Only the start of the game was run in MesenCE.

Pad routine: the one of the disk system, $EA4C (called at file 5 $95B3 and $9706, file 6 $7889, file 8 $6742). New buttons in `$F5`, held ones in `$F7`. File 5 $CF0C, which was named here before, is the loop for the microphone.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 5 $CEF1 waits up to 60 frames for noise in the microphone. It is number 2 in the table at $CB12, which the scene script uses: byte $6A, then the number (file 5 $B176 to $B17C, then $CB0F). `6A 02` is only once in the scripts, in file 13 at $8C46. File 13 is loaded together with files 12 and 14.

The scripts are run by file 5 $B2C2 (table of commands at $B91B). The texts of file 13 are about the second town: 公民館, ギロチンおでん屋, 喫茶「ミチ」, 駐車場, フーセンのトラ. The bytes around the microphone step are 03 03 03 00 07 6A 02 05 05 62 4D 0C 02 24 03 02 0F 49 3C 0C.

The step with the microphone gives 0 for a noise and 1 for silence ($CF08). The next command of the script, 05, skips what follows (`62 4D 0C`) after a 1 (file 5 $B2F1). So that part runs only after a noise.

The uses of the buttons are ordinary: walking and A and B (file 5 $9A32 to $9A74, file 8 $60F8 to $615D), and the texts and menus (file 5 $BB92 and $BBC3, file 6 $7C50, file 8 $6704).
