# Radac Tailor-Made (J)

Radac Tailor-Made (Japan).nes

- MD5: 2eb5302386181d47b6042a4670a01183
- SHA1: 41ae68b359399a802084eab421ba69c7a2da9064
- SHA256: 4b10eac8f2c8707e991c87df796f7bfe85bd40e184b71104ab7c802b8fdcda72

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C003, RESET $C000, IRQ $C006.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $C49C. They are read twice until both readings agree. $C5A6 leaves the new buttons in `$00`; the held ones are in `$04` (controller 1) and `$05` (controller 2).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

- Bank 7 $C78D: Start for the pause.
- Bank 7 $D157: Select.
- Bank 7 $DF1F to $E35A: A, B and Start in the menus, and the directions ($DFE8, $E027).

No combination of buttons is tested. Controller 2 is read, but no test of it was found.
