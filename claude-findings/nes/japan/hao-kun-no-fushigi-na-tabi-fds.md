# Hao-kun no Fushigi na Tabi (J) (disk)

Hao-kun no Fushigi na Tabi (Japan).fds

- MD5: 2a0cf7a6a3eab1798aee2bda57e5d967
- SHA1: 228f02a1e58d88b2e792f518f03aa9ce5e11f38b
- SHA256: 7e6568125f12fe7ae0c1415605656d92029d0d9e59e9b66fe93f904128fc1d5a

## Secrets

None found. The word DEBUG in the game belongs to the credits: it thanks the people who tested the game.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at file 16 $61CE. Buttons in `$6C`, `$65`, `$0486`, `$67`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word DEBUG

The text is "<<< DEBUG >>> MANY FRIENDS", a line of the credits.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
