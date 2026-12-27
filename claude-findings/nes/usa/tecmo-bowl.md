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

No secret was found. The word DEBUG is only part of the names of the makers.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C060, RESET $FFE0, IRQ $C060.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C211. Buttons in `$0F`, `$10`, `$0D`, `$0E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; no button code that leads to them was found.

### Version: first release

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C060, RESET $C000, IRQ $C3A0.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Tecmo Bowl (USA) (Rev 1).nes`.

### The word DEBUG

It is "DEBUGER" in the staff list at bank 1 $A47E.
