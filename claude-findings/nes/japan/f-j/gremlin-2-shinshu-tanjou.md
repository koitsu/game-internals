# Gremlin 2 - Shinshu Tanjou (J)

Gremlin 2 - Shinshu Tanjou (Japan).nes

- MD5: ac748b0974f9876d4056522f6324d2cc
- SHA1: cc319206fd3c82722f13c4fa77c921878dc9c769
- SHA256: a5a89e5fe79339c28785ce833ea59dbe8ff5c64118e0be11b9fb5e453d1ad8eb

## Secrets

### Sound test

1. On the title screen hold **A + Start** until the SOUND TEST appears (BGM, EFFECT, EXIT).

Confirmed: tried in the emulator.

The [American version](../../usa/f-j/gremlins-2-the-new-batch.md) does not have it.

### Passwords

They are not secret, but the nine passwords are the same as in the American version: **GBQK**, **BVKF**, **DXNH**, **CGMW**, **NJTD**, **ZFPJ**, **SHMC**, **VLBB**, **NXRD**. Choose PASSWORD on the title screen.

Confirmed: BVKF was entered with the buttons and started the game at the elevator. The others come from the list in the code.

## Technical details

Mapper 69, 8x16K PRG, 32x8K CHR. NMI $E318, RESET $E42A, IRQ $E3D7.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $C198. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test

While a game is started, hold **A + Start** (`$F7` = $90): bank 7 $C7D5 loads another program bank (`$E6` = $1C) and calls $9A12 in it before the stage begins.

Seen in MesenCE (26 December 2026): it is a **SOUND TEST** (BGM, EFFECT, EXIT), not a stage select. Hold A + Start on the title screen until it appears.

### Other places with more than one button

- bank 7 $C7D5: `lda F7; cmp #90; bne C7E5; lda #1C; sta E6; jsr C726; jsr 9A12; pla` (A + Start)

### Passwords

Bank 2 $8B5C compares the four letters at `$03E0` (A = $80) with nine entries; the addresses are at $8BE8, the letters from $8BFA. These are all the passwords there are.

Seen in MesenCE (31 December 2026): PASSWORD, BVKF entered with the d-pad, Start: `$F2` = 2 and the game begins at the elevator.
