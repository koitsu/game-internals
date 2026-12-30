# Terra Cresta (U)

Terra Cresta (USA).nes

- MD5: 55a9ae3277b79c74e159cac40593388d
- SHA1: 7815aa594bcf3300c5c142847433cc895464b176
- SHA256: 69b5c084bd304f6419056545fc1486678317918e4ab8ed1e3257455728d21b9d

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C709, RESET $C494, IRQ $C494.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$18`/`$19` held, `$1C`/`$1D` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The selection menu and the editor for formations are ordinary. Leftover: codes on the title (hold A and press Select, Start, Up or Down) at bank 0 $854E, one of them for no loss of lives (`$E4` = 3). The game jumps over them.
