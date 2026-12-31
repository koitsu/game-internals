# Star Force (U)

Star Force (USA).nes

- MD5: 090a59b5ef64e649c5b095b124ca375e
- SHA1: d7cd2740e286a2370664ab4b2e765b2f04811bb1
- SHA256: 5b19038ca076788c4cb28856801b42b770dcb230fe0ba0a6b6dc6027c76daf94

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8003, RESET $80E0, IRQ $80A2

Status: **from code, not yet run.**

Pad routine: $BACE. Held $F7/$F8, new $F9/$FA.
Bits: A 01, B 02, Select 04, Start 08, Up 10, Down 20, Left 40, Right 80.

### Result: no secret codes found

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $8071 | Start | pause |
| $8B91 | Start | starts the game |
| $8EE1, $8F46 | A, B | shoots, with auto-repeat while held |
| $8EFB, $8F60 | D-pad | moves the ship |

### Japanese version

The Japanese version (`japan/p-t/star-force.md`) has an invincibility code for two controllers. This version does not contain its comparison ($DA with `cmp #`) anywhere in the program.
