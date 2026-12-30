# Lost Word of Jenny - Ushinawareta Message (J)

Lost Word of Jenny - Ushinawareta Message (Japan).nes

- MD5: 243bf6bf06f1c10866b0ce3c10832b7b
- SHA1: d34b1cea8356258e92763dc813508d157199be1c
- SHA256: 2d4e217ebb4487c470645645f75e82fdad09e3570eb73573fcd7f7f461f2461c

## Secrets

### Start with every item

You probably also get all letters of the hidden words.

1. On the title screen press **Start**. A short screen comes before the first stage.
2. Wait until it has been black for a while, about five and a half seconds after you pressed Start. Then press **Select** and let go. If you press or hold it earlier, it does not work.
3. Press **Down, Right, B, Left, Right, A, Up, Down, A, Left, Up, B**.

One wrong button ends the attempt, and the game starts normally.

Confirmed: tried in the emulator. That the two filled lists are the items and the letters comes from reading the code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FC13, RESET $F548, IRQ $FCF5.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $DC7E. new `$30`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: start with every item

After Start on the title screen there is a short screen before the first stage. Press **Select** there within about four seconds and let go. Then enter:

**Down, Right, B, Left, Right, A, Up, Down, A, Left, Up, B**

(bank 6 $B139 to $B18A). You begin with all six entries of the first list filled (`$0233`-`$0238` = 1) and all six of the second (`$0570`-`$0575` = $FF); $DE9D does this.
I take them for the items and the letters of the hidden words, from code only.

- Holding Select already when the screen appears skips the check.
- One wrong button ends the attempt and the game starts normally.

Seen in MesenCE (26 December 2026): the code is accepted and all entries of both lists are filled in play (`$0233` and `$0238` = 1, `$0570` and `$0575` = $FF); without the code they are 0. Press Select only after the screen has gone black for a while: about five and a half seconds after Start worked, earlier presses did not.
