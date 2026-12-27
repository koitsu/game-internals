# Startropics II - Zoda's Revenge (U)

Zoda's Revenge - StarTropics II (USA).nes

- MD5: ec94cd3638f682e0d26218dcbb49d867
- SHA1: ec70c056b1ab957ea7e89662ec4554816b637aec
- SHA256: 47f7ffc7e2bb4a7655cc3026e2248795ca462140569401d0e2a47bd2458d42c7

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A test menu of the developers on the title screen is left in the game, but it is switched off, and no button can turn it on.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $FFAD, RESET $FFA0, IRQ $FFB5

Status: **from code, not yet run.**

Pad routine: bank 15 $C82B, the same method as the first game: controller 1 in $D0, then D-pad $D2/$D3, A $D4/$D5, B $D6/$D7, Start $D8/$D9, Select $DA/$DB.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

### Leftover: test menu on the title screen, switched off

As in the first game, the title screen ($E11A) and the stage code (bank 14 $A097) test the ROM byte at $8001. If it were not 0, Start and Select would choose other start-up paths, and Start would end a stage. The byte is 0 in every bank, so both are off.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 13 $82B0 onward | D-pad, A, B, Start | name entry and file menus |
| bank 14 $B11F, $B12B | Select, A | menu and actions on the map |
| $D8C2, $D8F6 | Select, A, B | text and choice boxes |
