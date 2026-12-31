# Mottomo Abunai Deka (J)

Mottomo Abunai Deka (Japan).nes

- MD5: dd280bff6b0e50fff1b4a8ce92f256cf
- SHA1: e9637724910b6799f07941d69a8f78e64a26ead5
- SHA256: a14002b5e3dd47b4eb46a2d0df58f96354e0fbd0caf2a09e8233ea5d490d1b89

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

The program still holds a code of eight buttons (Up, Down, A, A, B, Left, Right, A), but the makers cut the check. It does nothing.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C08C, RESET $C008, IRQ $C008.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$3E` held, `$3F` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $C4A2 compares the new buttons with the list 08 04 80 80 40 02 01 80 at $C687 (Up, Down, A, A, B, Left, Right, A), but the branch after the comparison is missing: `cmp $C687,x; lda #$FF; sta $5C`.
So every button switches the check off, and the part that counts right buttons ($C4B0) is never reached.
