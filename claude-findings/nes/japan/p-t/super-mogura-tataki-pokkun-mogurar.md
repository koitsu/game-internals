# Super Mogura Tataki!! - Pokkun Mogurar (J)

Super Mogura Tataki!! - Pokkun Mogurar (Japan).nes

- MD5: 26b7b89a02e27559b1a4643827c9d942
- SHA1: 6440aa751233aa91461c18f75af1b66fd562ca59
- SHA256: dd657680528145758c17dba9109ad91914dbc19c94cf61862f050b168ba804fe

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FC80, RESET $FF81, IRQ $FC92.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the game is played on a mat with twelve fields. Bank 1 $E3CD reads it twice: `$74` and `$75` held, `$76` and `$77` new. $E464 makes one number from them, `$06C8`. A routine for normal controllers is at bank 1 $FEBD, but nothing calls it.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The number `$06C8` is used at bank 1 $E6B1 and $E72D, always for one field at a time. No list of fields was found. The game is played with its own mat with buttons; `$76` and `$77` hold the mat.
