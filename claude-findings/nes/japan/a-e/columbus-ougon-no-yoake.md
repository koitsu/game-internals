# Columbus - Ougon no Yoake (J)

Columbus - Ougon no Yoake (Japan).nes

- MD5: 3161b79cfb31432fe0a071af336014b1
- SHA1: 5ae9ea6ff2aa76423579ca4fa5af56dee3a7178c
- SHA256: 892f2e676a16b1c696d11f8f7a259b9cdbc89a9228500cd8981f3d3fb89b19a9

## Secrets

### End every fight with Start

1. Press **Start** at the title picture. The first menu appears.
2. Hold **B + Up** on controller 2 and **B + Select** on controller 1.
3. With these held, press **A** on controller 1. Start does not work here. The line under the cursor is chosen as usual.
4. From now on **Start** ends a fight at once, and you win it.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F561, RESET $FF7D, IRQ $FF7D.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $FD27. `$22` / `$23` = held buttons of controller 1 / 2, `$26` / `$27` = new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Test switch

With **B + Up on controller 2** and **B + Select on controller 1** held, the switch `$017A` becomes $FF. With it on, pressing **Start** ends two things early: a scene or fight at bank 2 $815D and an object at bank 7 $F34C. It is a tool the makers used to get through the game faster. On which screen the buttons count is not known.

Tried in MesenCE (26 December 2026) without success (A was not pressed, see below): on the title and on the menu with the four kinds of game `$017A` stayed 0.

### Other places with more than one button

- bank 3 $91E8: `lda 22; and #60; cmp #60; bne 91F5; lda #FF; sta 017A; ldy 46; lda 9204,y` (B + Select)

### Read again in the code (26 December 2026)

**The missing button is A.** The check at bank 3 $91E8 stands behind the choice: the menu loop at $9192 must first see a new press of A on controller 1 (`$26`), then it looks at the held buttons `$23` (controller 2, $48) and `$22` (controller 1, $60). Start is not accepted in this loop, and a new press of B is ignored. The earlier tries did not press A.

**The menu:** the loop belongs to menu state 5 (`$A5` low bits, table bank 3 $8FF6). Bank 7 $F6B4 runs state $80 (the title picture, $9002, waits for A or Start) and right after it state $85, so state 5 is the first menu after the title picture. The other menu, state 4 (loop $90CE), does not have the check.

In a fight (loop bank 2 $8134) Start then goes to $816D, the same way as a won fight. Bank 7 $F34C does the same for an object.

To test: first menu after the title (`$A5` = $05), hold the buttons, press A: `$017A` = $FF. Then Start in a fight ends it.

Seen in MesenCE (26 December 2026): the buttons in the first menu set `$017A` = $FF and the game began as usual. No fight was reached.

Seen in MesenCE (26 December 2026): a fight with a pirate, started by hand (`$A8` = $83). With the switch set by the buttons in the first menu, Start ended the fight at once with the message that the fight is over, and the pirate was gone. With `$017A` = 0 Start did nothing and the fight went on.

Read again on 31 December 2026: controller 2 (`$23`) is looked at only for the test switch, and `$27` is never used. The other places are menus, the map and the fights, each for one button. Reset ($FF7D) looks at no buttons and clears the memory.
