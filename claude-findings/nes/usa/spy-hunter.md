# Spy Hunter (U)

Spy Hunter (USA).nes

- MD5: 9ab7e295be464c4a7a6fc3a79422b6e6
- SHA1: 73fc8e46d0bc6dc109f37974542f2dccfb3be67d
- SHA256: a2fd4a6b376d32f628eed5f586c1ab88560b83c8efea69e4f304860bac9e61d0

## Secrets

### Start with all three special weapons

1. Hold **A + B + Select + Start** on controller 1 while the game starts. The letters M, S and O appear on the screen.

Confirmed: tried in the emulator.

### Start with 10 cars

1. Hold **Select + Right** on controller 1 while the game starts.

You can have both: hold **A + B + Select + Start + Right**.

Confirmed: 10 cars were tried in the emulator. Both together comes from reading the game's code.

### Silent pause

1. During play press **A** on controller 2. The game stops, without any text.
2. Press it again to go on.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8861, RESET $8100, IRQ $8100

Status: **from code; all three secrets were run in MesenCE.**

Pad routine: $89AE. New $F5/$F6, held $F7/$F8.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: start with all three special weapons

Hold **A + B + Select + Start** on controller 1 while the game starts. You begin with three weapons already loaded.

The check is $AE59: with the D-pad ignored, all four buttons must be down. It then sets the weapon count $0168 to 3 and fills the weapon list at $0165 with types 3, 2 and 1.

Seen in MesenCE: $0168 is 3, the list is 3, 2, 1, and the letters M, S and O are shown on the screen.

### Secret: start with 10 cars

Hold **Select + Right** on controller 1 while the game starts. $AE7F then sets the car counter $0111 to 10.

Normally the counter starts at $FF, which means no car is lost during the opening time limit, and drops to 0 when that time is over ($AD8B). With 10 in it, that step is skipped.

Seen in MesenCE: after the first car was lost, $0111 was 9.

Holding all five buttons (A, B, Select, Start and Right) gives both.

### Secret: silent pause on controller 2

During play, press **A on controller 2** to freeze the game. Press it again to go on. The code is $81FC-$8209. It draws nothing and plays nothing, so it looks like a tool for the makers.

Seen in MesenCE: the game stops without any text and goes on after the second press.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $82CC | Start in play | starts an event kept in $0178, most likely the call for the weapons van. In MesenCE nothing visible happened, and the game did not pause |
| $B823 | Select in play | changes the chosen special weapon |
| $B86A | A in play | fires it |
| $B06C-$B0BE | Start | skips the title screens |
