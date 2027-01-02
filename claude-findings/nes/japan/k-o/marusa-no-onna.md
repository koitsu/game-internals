# Marusa no Onna (J)

Marusa no Onna (Japan).nes

- MD5: 7bbf1c410ea57d53824202ff6bc8cac6
- SHA1: 4236b5c02cb2b61cf745a07074af48bf787acaab
- SHA256: e731872898fa66afeca1a22d85f287a38a79f1e073e4c21260bdb3eea07dfdb6

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F8A5, RESET $FFE8, IRQ $FFE8.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 5 $B22A, controller 1 only. Held buttons in `$32`, new ones in `$36`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Every use is ordinary: Start or Select to leave the opening (bank 7 $C14F), Start and Select on the title ($D454), A held for fast text ($C62E), and A, B and the D-pad for the menus and for looking around ($CEE2 to $DF4C). Controller 2 is never used. Reset looks at no buttons. The password was not read for special words.
