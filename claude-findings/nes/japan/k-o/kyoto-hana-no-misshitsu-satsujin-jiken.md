# Kyoto Hana no Misshitsu Satsujin Jiken (J)

Kyoto Hana no Misshitsu Satsujin Jiken (Japan).nes

- MD5: 043a089faa9280e64b4d1e020caf326b
- SHA1: 5a4e9b6457339223cd3956e218f59a9fef77436b
- SHA256: 161a77407905ca22a5e53db56641436f4bc1d2376417c6bdb1d5aaaf7098988c

## Secrets

### A chapter choice that you cannot open

The makers left a choice of 12 chapters in the game: a black screen with one number. **Right** and **Left** change it, and **A** starts the story at that chapter. We found no way to open it with buttons. In the emulator it worked after we had changed the game itself; the calendar on the wall then showed the number of the chapter.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C100, RESET $E100, IRQ $E791.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $E2C0, read until two results are the same. New buttons in `$17`, held ones in `$19` (controller 1). Controller 2 is read into `$18`, but not used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The chapter choice

The story is a list of commands; `$28`/`$29` points to the next one, and bank 7 $C431 is the table of their routines. Command $34 ($C946) sets `$21` = $40, and that opens the screen at bank 7 $FF29: Right and Left change `$5B` between 1 and 12, A goes on. Command $31 ($C918) then jumps to one of several addresses, by the number in `$5B`.

Both stand at the very start of the list, at $80F9 (bank 6): `34 31`, then 12 addresses. The first one is $8113, right behind them. A new game begins at $8113 ($D54D), so it passes the choice by. The ROM holds the address $80F9 nowhere, and the routines that set `$28` to a fixed number use $8000, $80BC, $80DB and $8113.

Seen in MesenCE (1 January 2027): the start address at $D54D was changed to $80F9. The screen with the number came. 1 led to the name page, and 2, 6 and 12 to the room with the calendar showing 2, 6 and 12. Without the change neither routine ran.

The other uses are ordinary: the title with START and CONTINUE (bank 7 $D5E8 and $D74D), the arrow and the menus ($CC76, $D1B3, $ED46, $F2FD), and A to go on. Reset looks at no buttons. The password was not read for special words.
