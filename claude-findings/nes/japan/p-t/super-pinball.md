# Super Pinball (J)

Super Pinball (Japan).nes

- MD5: dddb92323579bd4677a40ca07116eab0
- SHA1: d1ee8b27eab750865bf252e53b5f9a72a08cfa05
- SHA256: bd34a56333bfb8ff1e5661ae7cac3cb4af46daf05624c9a5bf8b5170a2985d07

## Secrets

### Hidden picture with the names of the makers

You need two controllers. Hold exactly these buttons on both of them, press Reset (or switch the game on), and let go a second later:

- **Picture 1:** controller 1 **B + Select + Start + Down**, controller 2 **A + Up**.
- **Picture 2:** controller 1 **A + Select + Start + Right**, controller 2 **A + B + Left**.

Instead of the title you see a young woman in a bikini, sitting on a car at the beach. A small sign gives the names of the makers: NAKAKUMA, TOMONAGA and SAITOH in picture 1, KOUTAROU and R. GOH in picture 2.

A button ends the picture after a moment, and it also goes away by itself. Then the normal title comes.

Confirmed: both were tried in the emulator with Reset. With one button missing the normal title came.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C103, RESET $C100, IRQ $C106.

Status: **read in the code and tried in MesenCE;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 0 $8510, bank 1 $95C9. These two and bank 3 $89DA put the held buttons in `$0645` (controller 1) and `$0646` (controller 2). The game itself uses another routine, bank 7 $C44A: `$23` and `$24` held, `$21` and `$22` new, with all bits the other way round (A=01 ... Right=80).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The hidden picture

Reset goes to bank 7 $C221, which calls bank 3 $8006. That reads both controllers and compares them:

- $8009: `$0645` = $74 and `$0646` = $88 gives `$0424` = 6.
- $8017: `$0645` = $B1 and `$0646` = $C2 gives `$0424` = 7.

`$0424` is the number of the picture that bank 3 $8030 builds. The game also calls $8006 at $C63E, when it goes back to the title after a game; by the code the buttons work there too, which was not tried.

Seen in MesenCE (1 January 2027): with Reset and the right buttons, `$0424` was 6 or 7 at $8055 and the pictures came. With controller 2 holding only A, $8055 was not reached. The picture was still there after 15 seconds without a button, and gone after 50.

### Other places

- Bank 7 $D9F1 to $DABB: A for the right flipper, any direction for the left one.
- Bank 7 $C252: Start and Select set `$04A0` to 0 and 1, only when `$04A3` is odd; what this does was not worked out. $DC2B and $DC35: a page that goes on with A or Start.
