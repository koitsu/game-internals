# Breeder (J) (disk)

Breeder (Japan).fds

- MD5: d2dd333821bfbf8acb7233e8e217f7f5
- SHA1: 1f23d139c9b7438043c2479e2b316d05ee859601
- SHA256: fa491926c6f6c7a572cb9b6b296f4f290fd14c675a4cc93d8567a2656b990ec0

## Secrets

None found. Most of the game was only checked by a script, and nothing was tried in the emulator.

The game disk still holds a tool of the makers, a page called DISK CARD INFORMATION. The game never starts it, so no buttons lead there.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at file 0 $61F3, file 1 $B97A. Buttons in `$20`, `$21`, `$24`, `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Leftover: FMC DATA MONITOR (cannot be reached)

The program of the opening (file 0, loaded at $6000) has a small tool at $8000-$8668. Its texts are PLEASE SET DISK CARD, CHECK AND LOAD NOW, LOAD COMPLETED, "FMC DATA MONITOR VER 3.2", DISK CARD INFORMATION, MAKER CODE, SIDE, GAME NAME, VOLUME, RESERVE, COLD START, GAME VER, DEBUG VER, BLOCK FILE, CRC SUM, TOTAL BYTE and ERROR NUMBER. "DEBUG VER" ($8609) is one field of the disk header that the tool shows.

Nothing starts it. The opening starts at $6000 (vector $DFFC) and stays between $6000 and $7500. The only jump from below $8000 into the tool ($7EB2, `jmp $82C1`) is in a left-over copy of code of the other disk side: the same bytes are at $7EB2 in file 1, where $82C1 is the game's own code.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
