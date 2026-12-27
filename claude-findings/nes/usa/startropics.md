# Startropics (U)

StarTropics (USA).nes

- MD5: 919f2a69c9ad83f6969e655df7b16a8c
- SHA1: 0372a5a3e2c8c96a459f0fd83c05437bc3af44d1
- SHA256: ff20d5e9600565ae61e4eae6594c9f1e55e2a748a46bba0c88285140420a219a

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A test menu of the developers on the title screen is left in the game, but it is switched off, and no button can turn it on.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $FFAD, RESET $FFA0, IRQ $FFB5

Status: **from code, not yet run.**

Pad routine: bank 15 $C7EC, read four times into $01C2-$01C9. Controller 1 ends up in $D0, then each group gets a value and a "newly pressed" flag: D-pad $D2/$D3, A $D4/$D5, B $D6/$D7, Start $D8/$D9, Select $DA/$DB.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

### Leftover: test menu on the title screen, switched off

At $E112 the title screen looks at the ROM byte at $8001. If it were not 0, Start, Select, and Select + Start would each open a different start-up path ($933D, $E140, $9350). A second test at bank 14 $A190 would let Start end a stage by setting $5E to 3. The second byte of every bank that could be there is 0, so both are off on a real cartridge.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 13 $8395 onward | D-pad, A, B, Start | name entry and file menus |
| bank 14 $B207-$B227 | Select, A, B | menu and actions on the island map |
| $E9BC, $E9EB | Select, A, B | text and choice boxes |

### Reset

$E06B checks for the text "STARTROPICS RD3" at $0100 to tell a reset from power-on. That only decides how much memory is cleared.
