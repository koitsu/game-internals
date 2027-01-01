# Tecmo Bowl (J)

Tecmo Bowl (Japan).nes

- MD5: a58a2158861f6c040ccc95818a140dbe
- SHA1: 8d0be2da821e1bb082929bd06385b1f98da341e5
- SHA256: d6895fad0688fa33310495abe81a8f5676e1af7212b23913c812c0f22338e15f

## Secrets

### Stop the names in the ending

1. In the ending the names of the players and the staff move up the screen. Press **A** there: the names stand still.
2. Press **A** again to go on.

Confirmed: tried in the emulator; the ending was started by hand.

The word DEBUG in the program is only part of the names of the makers.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C060, RESET $BFE0, IRQ $C060.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $C211. Buttons in `$0F`, `$10`, `$0D`, `$0E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word DEBUG

It is "DEBUGER" in the staff list at bank 1 $A43A.

### The stop in the ending

Bank 1 $8204 is the ending. Its texts are scripts ($99D3, from $B20A), and for every step of the picture the game calls $9DDE: a new A in `$0F` plays sound $2A and waits in a loop for the next A, then plays sound $2B. The American versions have the same code at the same address.

Seen in MesenCE (31 December 2026); three bytes at bank 1 $805E were changed in the memory of the emulator, so that Start on the title led to the ending. After A, `$BE` (the height) and `$84` (the place in the text) stayed the same for 300 frames, and after the next A they went on.
