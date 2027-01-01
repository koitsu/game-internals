# Nobunaga's Ambition (U)

Nobunaga's Ambition (USA).nes

- MD5: 5879acf9557176d2d1f670e51ee9aa6a
- SHA1: 1f7d440085e9bc17fa22b23744d611e69b978c07
- SHA256: fa2ceb4df19338823f32f66440399c5b6b46e6602c4b9dc968f2f6b091ec842a

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 499 routines.

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0DA, RESET $C000, IRQ $C139.

Status: **from code, not yet run.**

Pad routine: $C628, called in the NMI. `$6E` / `$6F` controllers 1 and 2 held.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

The game logic is Koei bytecode, as in Genghis Khan. All instructions in its 499 functions are known.

Programs get the pads with system call 6. All uses:

| Code | Buttons handled |
|---|---|
| bank 0 $80A5 to $80D0, $81C7 to $81E2, $890A to $8925 | wait for any button, on either controller |
| bank 15 $D14E | reads the controller of the player whose turn it is |
| bank 1 $AC36, $AEA5, $B1C7, $B6D9; bank 2 $8490, $85B0; bank 15 $D42A | directions, A, B |
| bank 0 $8605, $8623; bank 15 $D28C | any button |

`switch` compares the whole pad byte. Select and Start are never named, and no sequence is stored or compared.

### Reset

No button is read there.
