# Holy Diver (J)

Holy Diver (Japan).nes

- MD5: 975a4d99639579074efaa812acfdc486
- SHA1: 6c08b7994ffb7e3a182adc9b21b5ad8bde30f05a
- SHA256: 8922e61b7b5f5c62a56c5a03d473bd4342ba91ffb09130e42826e91b178b2e04

## Secrets

### As many lives as you want

You need two controllers.

1. At the start of the first stage, jump down to the small ledge on the left side of the twisted pillar, and from there **onto the top of the pillar**. Stand still.
2. Press **Start** on controller 1. The page with ITEM and MAGIC opens; PLAYER shows your lives.
3. Hold **A + B** on **controller 2** (no other button) and press **Start** on controller 1 to close the page.

You have one life more. Repeat steps 2 and 3 as often as you like. Nothing else shows that it worked: open the page again and look at PLAYER.

It works only at this height in the first picture of the first stage.

Confirmed: tried in the emulator, three times in a row (3 lives became 6).

## Technical details

Mapper 78, 8x16K PRG, 16x8K CHR. NMI $C067, RESET $C000, IRQ $C0CB.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $C18C. Held buttons in `$42` (controller 1) and `$43` (controller 2).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The extra life

Bank 7 $F1AE runs when Start closes the page with the magic. It adds 1 to the lives `$048F` ($F1CC) if all of this is true:

- the stage `$66`, the part of the stage `$80` and `$03B0` are 0,
- the height of the hero `$03A0` is $A0,
- `$43` is exactly 3 (A + B on controller 2). This is the only use of controller 2 in the game.

The top of the first pillar is $A0; the ledge before it is $C0 and the start $60. In a normal jump the height goes past $A0, so you would need luck to open the page in the right moment in the air.

Seen in MesenCE (1 January 2027): on the pillar `$03A0` = $A0; `$048F` went from 3 to 4, 5 and 6, and the page showed PLAYER 6. Controls at the same place, all without effect: nothing on controller 2, A + B on controller 1, only A on controller 2, A + B + Select on controller 2. At the start of the stage ($60) A + B on controller 2 did nothing either.

The other uses are ordinary: walking, ducking, jumping ($D937), shooting, Up and Down to choose the magic ($F139, $F171), Select to switch the magic on and off ($E2CA), Start ($E29B). In the demo (`$63`) the buttons come from a list ($C1AC). Reset looks at no buttons.
