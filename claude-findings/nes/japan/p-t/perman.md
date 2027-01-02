# Perman (J)

Perman (Japan).nes

- MD5: 1b9f650a256e13eca0a4c12603a3c58e
- SHA1: 2d3293b8ae2ff4ef0eced2cbd88e5cec7ed189ff
- SHA256: f159eaa1756b3f007595b54b090d2cd806040a9a52e241459c6d20600d5345cc

## Secrets

### Start at a later stage

1. Switch the console off. Hold one of these while you switch it on, for about two seconds:

| Hold | You start at |
|---|---|
| A | stage 2 |
| B | stage 3 |
| A + B | stage 4 |
| Select | stage 5 |
| Select + A | stage 6 |

2. Let go. Press Start until the title with START and CONTINUE is there.
3. Choose **CONTINUE**. With START you begin at stage 1 as always.

It works only when you switch the console on, not with Reset.

Confirmed: tried in the emulator with A, B and Select + A. The other two, and that Reset does not work, are from the code.

## Technical details

Mapper 32, 8x16K PRG, 16x8K CHR. NMI $EF26, RESET $EE2C, IRQ $EE2C.

Status: **read in the code and tried in MesenCE;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $F462. Held buttons in `$DD` (controller 1) and `$DC` (controller 2, which the game does not use).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Correction: `$01A2` is not a button variable, as we wrote here before. It is the random number (bank 7 $F478).

### Choosing the stage

RESET reads the controllers once ($EEA8). If `$01A4`/`$01A5` are not $23 $45, the console was just switched on, and $EED6 takes the lowest three bits of `$DD`. 6 and 7 become 0. The number goes to `$01A6` (stage, 0 to 5), and the table at $CB17 gives `$01AA`.

Bank 3 $A382 is the title. START puts 0 into `$01A6` ($A3D4), CONTINUE (`$01AB` = $80) leaves it alone. The demo keeps it in `$018E` and puts it back ($A1F0).

Seen in MesenCE (1 January 2027): `$01A6` was 1 with A, 2 with B and 5 with Select + A, and the screens said STAGE 2, STAGE 3 and STAGE 6. All three buttons gave 0 and STAGE 1. Controls: no button and CONTINUE gave STAGE 1; A held and START gave STAGE 1.

### Other uses

Start for the pause (bank 6 $8D8D), Select, Up and Down in the title (bank 3 $A353), and the play. No other combination is tested.
