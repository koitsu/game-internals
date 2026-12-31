# Wizardry III - Diamond no Kishi (J)

Wizardry III - Diamond no Kishi (Japan).nes

- MD5: ac2a796a755eda7906c7510db3082c98
- SHA1: 7fa267ac3604dc7a0abd2d733746e37f775523aa
- SHA256: 4dc491872a55a301188ad23ef835472d7fc3951809afe4900784cdbc77b62a48

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB86, RESET $FB52, IRQ $FEEE.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$19` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The reads of $4017 bit 2 are for the Turbo File, a box from ASCII that stores saved games, not for a secret. The other places are menus.
