# Ginga Eiyuu Densetsu (J)

Ginga Eiyuu Densetsu (Japan).nes

- MD5: d53dc94a88e0162a9efb3b0fdaca7537
- SHA1: 9f99e2a1edff7b9ee71ffa9335043614c52abe7a
- SHA256: 37fa4c0db9fbfabcf95b18120585ff5f36b27722efc5ab0c237324dbdcc3297f

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E8E9, RESET $E800, IRQ $F153.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words. Nothing was run.

Pad routine: the controllers are read at bank 7 $F18D. Buttons in `$F5`, `$1C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison that the script found belongs to the fading of the colours, not to a name.
