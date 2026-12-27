# Banana (J)

Banana (Japan).nes

- MD5: aafe2417bf8a69f02471afc2c7b480cc
- SHA1: 04033de2bd71cd5f73904e8faa5a32b134685daf
- SHA256: d7c9054b665899a9ff4e02ec3d8d6865fbf5a758bb76d9f4ffbbe83a7c9b3f0e

## Secrets

None found. Most of the game was only checked by a script, and nothing was tried in the emulator. There may still be a secret that was missed.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $FE06, RESET $FE72, IRQ $FE20.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 1 $F23A, bank 1 $F90D. Buttons in `$E0`, `$12`, `$E2`, `$E3`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Compared name

Bank 0 $B42C compares 16 loaded bytes in `$0500` with the text "BANANA DES..." ($B4A0); if they differ it shows LOAD ERROR. This is the check that loaded data belongs to this game, not a code.

### Other places with more than one button

- bank 1 $F591: `ldx E0; inc E0; cmp #B0; beq F59B; inc E6; ldy E6; bne F5A0; rts` (A + Select + Start)
