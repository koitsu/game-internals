# Monster in My Pocket (U)

Monster in My Pocket (USA).nes

- MD5: 35db312f3cb09b7437a9627560807191
- SHA1: 98da066e6fcaa22b5f71c99d862c5ff91a32367f
- SHA256: cc9e9e91985e48c20645fe19220241766cce761e4532dcb7707f49a24af8971a

## Secrets

### Stage select (switched off)

A stage select with a code is still in the game: **Right, Left, Down, Up, A, B** on the screen where you choose the character.

Tried, but it did not work: this version jumps over the check, so no button does anything. With the value set by hand a STAGE SELECT screen does appear, before the screen where you choose the character.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FD1F, RESET $FC3D, IRQ $D843.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FE9E. new `$40`, held `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Leftover: stage select

On the screen where you choose the character press **Right, Left, Down, Up, A, B** (bank 1 $BCC5, table $BD32). A sound would play and `$07F7` would no longer be 0, but the check is never reached (see below).
With `$07F7` set there is a **STAGE SELECT** screen (bank 5 $B1CC, text at $E94F). **B** changes the stage, 1 to 6 ($B219).

A wrong button only starts the code over. `$07F7` is cleared when the title comes again.

Seen in MesenCE (26 December 2026): the code does nothing. The PLAYER SELECT screen runs $BCA0, and at $BCC2 a `jmp $BCEA` skips the check at $BCC5. In 84 frames $BCB2 ran 84 times and $BCC5 never; no other place in the ROM points to $BCC5. `$07F7` stays 0. With `$07F7` = $FF written by hand at $B1CC a screen "STAGE SELECT 1" came between the title and PLAYER SELECT. It is not part of the Continue menu: at GAME OVER, with `$07F7` = $FF, there were only CONTINUE and END.
