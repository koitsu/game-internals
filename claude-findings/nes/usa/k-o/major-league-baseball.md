# Major League Baseball (U)

Major League Baseball (USA) (Rev 1).nes

- MD5: 8ff00b9f6e1b0d4501804313fa7a6365
- SHA1: b7f6b2fc33d6d97ce0faa6fdf3eeabff33c5cd8a
- SHA256: fabc7b9e293d1a6572259f17f4dae533fbbd103daca12d11ec7e106e76fd5fc7

Major League Baseball (USA).nes

- MD5: 33d9e0ed69967591dff54ba95363f98b
- SHA1: bbd64bc72603aea0c7656ec1772c0caf6cf0b586
- SHA256: e2430911b3a18a4b0a4cc846709b90f8213e5689e7c66e02c970368deda5d9d2

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $84A0, RESET $8000, IRQ $851E.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $80D1. Buttons in `$0305`, `$0116`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list 01 04 03 01 at bank 0 $A8E4 is how many players of each kind a team needs, not a code.

### Read in the code

All tests of `$0305`, `$0306` and `$0116` are for menus or play. A or Start during the demo goes back to the beginning ($80E5). At $B611 B is tested, but both ways lead to the same place. No password was found. The first version has the same button tests, except that it tests four directions of controller 2 one by one where Rev 1 does it in one go.
