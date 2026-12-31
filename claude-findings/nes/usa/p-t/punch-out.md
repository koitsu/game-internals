# Punch-Out!! (U)

Punch-Out!! (USA).nes

- MD5: 207d7d37d0af3525f3bb2d90e280b339
- SHA1: 0dbc137e7ba18dea3006d028c09227cd636e349b
- SHA256: 2f06867500d5bc105cfa30f041fcb6bf5934d6b464779fbc4b041203af72b052

## Secrets

### Special pass keys

1. In the title menu choose "continue".
2. Enter one of these numbers. For the last digit the button is important:

| Number | Confirm the last digit with | What you get |
|---|---|---|
| **007 373 5963** | **A** or **Start** | the last fight, against Mr. Dream, at once |
| **135 792 4680** | hold **Select** and press **A + B** together | ANOTHER WORLD CIRCUIT, a second circuit |
| **106 113 0120** | hold **Select** and press **A + B** together | the names of the makers |

A and B must be pressed in exactly the same moment, while Select is already held.

Confirmed: tried in the emulator.

Three more numbers should only give a busy signal and then the menu again: **075 541 6113**, **800 422 2602** and **206 882 2040**. This comes from the code; they were not tried in this version.

These are the same numbers as in [Mike Tyson's Punch-Out!!](../../multi/mike-tysons-punch-out.md). Only the last opponent is different.

## Technical details

Mapper 9, 8x16K PRG, 16x8K CHR. NMI $A008, RESET $A000, IRQ $A000.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 6 $AF78. Buttons in `$E0`, `$06A1`, `$06A0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- The six numbers are at 16K bank 3 $ADA2 (runs at $8DA2), one digit in each byte. The checks end with a flag for each number.
- Bank 6 $A428-$A472 asks for the flags and chooses the next scene for `$0B`: 5 for the last fight, 4 with `$013E` = 1 for the second circuit, 7 for the names of the makers. The other three numbers go to $A40F.
- $A1FE compares NINTENDO.1990RD3 with the RAM at `$0160`; this is how the game sees that the memory survived a reset.

### Seen in MesenCE

The ten digits were written to `$0120`-`$0129` by hand, then the last digit was confirmed with the buttons. 007 373 5963 and A: `$0B` = 05, picture "THE DREAM FIGHT", Mr. Dream. 135 792 4680 with Select, A and B: `$013E` = 01, `$0B` = 04. 106 113 0120 in the same way: `$0B` = 07.
