# River City Ransom (U)

River City Ransom (USA).nes

- MD5: 6ab1dde329ce81cb2ee24ff1f549bd7a
- SHA1: 50ddef044cbcdd681198697093858b82ef26bc8f
- SHA256: 276c1a1a37685717c0d808490100874a949ea79b68bdef0fcaeeab4586a72f62

## Secrets

### Hidden portraits

A screen with pictures of the two heroes and their Japanese names, くにお (Kunio) and りき (Riki). It changes nothing in the game.

1. Press **Start** to pause and open STATUS (the fourth word; **Left** and **Right** move, **A** opens).
2. Hold **Select + Right** on controller 1 and **Left** on controller 2, and nothing else.
3. The portraits appear. **A** or **B** goes back.

Confirmed: tried in the emulator.

### Leftover

A function of the developers for skipping an area is still in the game, but it cannot be used.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF4F, RESET $FF76, IRQ $F1D9.
Status: **from code; the hidden screen was run in MesenCE.**

Pad routine: bank 7 $FD82. New presses in $EE/$EF, held buttons in $F0/$F1 (controller 1/2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: hidden portrait screen

1. Pause with **Start**. Left and Right change the page ($06D0, 0-4); A opens it.
2. Open STATUS (page 3, the fourth word), the screen that lists PUNCH, KICK, WEAPON, THROWING, AGILITY, DEFENSE, STRENGTH, WILL POWER, STAMINA and MAX POWER (bank 5 $B8D2, screen $29).
3. There, hold **Select + Right on controller 1** and **Left on controller 2**, with nothing else held.

The check is at bank 5 $B92B: $F0 must be exactly $21 and $F1 exactly $02.

It opens screen $45, which nothing on the menu leads to: portraits of the two heroes with their Japanese names, くにお (Kunio) and りき (Riki). The picture was drawn from the ROM data to see what it is. **A** or **B** leaves it. It changes nothing in the game.

Seen in MesenCE: the page is called STATUS. The two portraits and names appear, stay after the buttons are let go, and A goes back to the menu.

### Leftover: area skip

$F985 checks for A held plus a new Select and advances the area. Nothing found calls it, so it cannot be used.

### Other checks

| Where | What |
|---|---|
| $F533-$F5C4 | Title menu: Select, Start, directions |
| $F734 | Start opens the pause menu |
| $F7AC | Select in play, normal function |

### Reset

No warm-boot check that unlocks anything and no reset counter.
