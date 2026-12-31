# Shadowgate (J)

Shadowgate (Japan).nes

- MD5: 714536f0d0fd13b00e1752880e5d792a
- SHA1: d81dfa2c75fa57eb8785d1f9c803f39bff84491b
- SHA256: 3129ab7450dd7900a1edbc0b907dfdd17739a83f7fe853931511f877806f0965

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ECA3, RESET $E800, IRQ $EB49.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $CDFD looks for the mark SHADOW in the save RAM, and $F2D1 fades colours. For the American version see [Shadowgate (U)](../../usa/p-t/shadowgate.md).
