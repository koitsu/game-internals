# Tecmo Bowl (U)

Tecmo Bowl (USA) (Rev 1).nes

- MD5: fc18c841dc33d4a837779b019c7fe8a6
- SHA1: 22faa1b3cf5cdddfacfbe1a67ebcb91b586d06f8
- SHA256: b3ff470a057fa4b60bbc50a2f4d857da2f8701235c7283470a242c3ebcb56b9b

Tecmo Bowl (USA).nes

- MD5: 3460e9569a9e4d406beaab6c33ed184b
- SHA1: fb6e0b60e701c6f6387c5b213e338704c92d39f2
- SHA256: 9ca84d709f96fa50ceaa4b3bdc36ff63f7d711c31a596937c8c70797a8df729f

## Secrets

### Stop the names in the ending

1. In the ending the names of the players and the staff move up the screen. Press **A** there: the names stand still.
2. Press **A** again to go on.

Confirmed: tried in the emulator; the ending was started by hand.

The word DEBUG in the program is only part of the names of the makers.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C060, RESET $FFE0, IRQ $C060.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $C211. Buttons in `$0F`, `$10`, `$0D`, `$0E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Version: first release

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C060, RESET $C000, IRQ $C3A0.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Tecmo Bowl (USA) (Rev 1).nes`.

### The word DEBUG

It is "DEBUGER" in the staff list at bank 1 $A47E.

### The stop in the ending

Bank 1 $8204 is the ending. Its texts are scripts ($99D3, from $B20A), and for every step of the picture the game calls $9DDE: a new A in `$0F` plays sound $2A and waits in a loop for the next A, then plays sound $2B. The address is the same in both American ROMs and in the Japanese one.

Seen in MesenCE (31 December 2026), Rev 1; three bytes at bank 1 $805E were changed in the memory of the emulator, so that Start on the title led to the ending. After A, `$BE` (the height) and `$84` (the place in the text) stayed the same for 300 frames, and after the next A they went on. Control run with B: the names never stopped.
