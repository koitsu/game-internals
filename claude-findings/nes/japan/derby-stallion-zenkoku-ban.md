# Derby Stallion - Zenkoku Ban (J)

Derby Stallion - Zenkoku Ban (Japan).nes

- MD5: a29a8a9370bf5edb78e75aa057cc2138
- SHA1: 270fffc6fc99a34a93a9ca9c4311d54106fdc591
- SHA256: 750b4c525c02e84dcfe73520b286f3bfe375f9f6bc01a017990ba58b21a72a6b

## Secrets

### Hidden values of a horse

1. On the ranch screen choose a **young horse** with **A**, so that its page opens. It does not work with mares for breeding or in the training stable.
2. Press **Select, Left, Up, Left, Up, Right, Up, Start** on controller 1.
3. A page with the hidden values opens: SPD, STM, GUT and STB with two numbers each (by the code now and at most), then POP, GRW, DRT, HLT and REG.

Confirmed: tried in the emulator.

### A lot of money

1. On the ranch screen press **B**. In the menu that opens go **Up** once to the last line (終了, end) and press **A**.
2. The game says goodbye with a picture of a horse. When the text is complete, press **Select**. The menu TURBO FILE with three lines comes. You do not need a Turbo File.
3. Leave the arrow on the first line and press **Right, Up, Left, Left, Down, Up, Down, A**.

You have a very large amount of money, about 330 times as much as at the start. **Be careful:** the game also notes that you have already seen the ending. So by the code it will not come any more in this game when you win all the big races.

Confirmed: tried in the emulator.

### Picture viewer

1. On the title with CONTINUE and NEW GAME hold **B + Right** on controller 2.
2. Press **A** on controller 1. A page full of small pieces of the game's pictures opens.
3. **Left, Right, Up** and **Down** on controller 1 show other pages (0 to 31). **B** goes back to the title.

Confirmed: tried in the emulator.

### See the ending

1. On the title screen do nothing and wait for the demo.
2. Hold **B + Up** on controller 2 when the demo starts. The ending is shown instead.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8000, RESET $FFC0, IRQ $8003.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 0 $8072. `$2C` (pad 1) / `$2D` (pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. (Wrong order, see below; so all button names in this old part are wrong.)

### Secret 1: hidden values of a horse

On the page with a horse's data press **Down, B, Start, B, Start, A, Start, Up** (bank 1 $8B4C, table $CBB6). A page with **nine more values** of that horse opens ($F476, list $F4E7).

### Secret 2: a code in a menu with three choices

In the menu at bank 1 $AF1B press **A, Start, B, B, Select, Start, Select, Right** (table $EF6D). `$6105` becomes 50 and `$6172` becomes 2 ($AFD9).
`$6172` makes the game call another routine when it starts (bank 2 $800A). I do not know what you get.

### Secret 3: controller 2

- **Hold A+Left on controller 2** when you choose on the first screen (bank 1 $84B8): a page opens where the D-pad chooses a number from 0 to 31 ($F41F). It looks like a **sound test**.
- **Hold Start+Left on controller 2** at the start of bank 2 $8004: another path ($807C) that I did not follow.

### Read again in the code (26 December 2026)

**All button names in the old text are wrong.** The pad routine at bank 0 $8072 shifts with `ror`, so the bits are the other way round: **A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80**. The tables read with this order:

- Secret 1, table $CBB6: `04 40 10 40 10 80 10 08` = Select, Left, Up, Left, Up, Right, Up, Start.
- Secret 2, table $EF6D: `80 10 40 40 20 10 20 01` = Right, Up, Left, Left, Down, Up, Down, A.
- Secret 3: `$2D` = $82 is B + Right, `$2D` = $12 is B + Up.

**Secret 2:** `$6104`/`$6105` is the money. A new game has `$6104` = 15 and `$6105` = 0; `$6105` = 50 is about 330 times as much. `$6172` = 2 is the mark "all big races won": normally bank 2 $A437 sets it when all of `$6161`-`$616C` are won. Bank 2 $806C shows the ending when it is 1.

**Controller 2, B + Up:** read at bank 2 $8004, when the demo starts after waiting on the title (`$34` not 0). It shows the ending ($EDA9, $EFA4).

Still open: which menu is run by bank 1 $AF1B.

To test: (1) horse page, code: the page of $F476 opens. (2) menu, code: `$6105` = 50, `$6172` = 2. (3) `$2D` = $82 at the first choice: page of $F41F. (4) `$2D` = $12 when the demo starts: ending.

Seen in MesenCE (26 December 2026): B + Right on controller 2 and A on the title: a page with picture pieces (letters, numbers, landscapes); Right and Up changed the page, B went back. So it is not a sound test, as was thought from the code. B + Up on controller 2 held from the title on: when the demo should start, a horse ran by at night and the text of the ending rolled past; without the buttons the demo was a race.

### Corrections: the menu and `$6172`

- Bank 1 runs at $C000, so $AF1B is $EF1B, $8B4C is $CB4C and so on. The menu $EF09 is the one for the ASCII Turbo File. It is opened with Select on the goodbye screen $C4D5, the last line of the menu under B.
- `$6172` = 2 means "the ending has been shown". It is 1 when all of `$6161`-`$616C` are won ($A428), and showing the ending makes it 2. The code does not change the list of won races.
- The horse page is $CB40; a horse has 100 bytes from `$6180` on, a new game has no young horse (`$611F`).

Seen in MesenCE (26 December 2026): new game, money code as described: `$6105` = $32, `$6172` = 2 ($EFD9 ran). Horse: a young horse was made by hand (`$611F` = 0) with ten known values; the code opened the page ($F476) with exactly these values.
