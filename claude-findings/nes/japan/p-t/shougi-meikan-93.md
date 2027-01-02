# Shougi Meikan '93 (J)

Shougi Meikan '93 (Japan).nes

- MD5: ed5d8d95636f01525ef005b80c290376
- SHA1: ee9702d6c21f8e849ef62c54ea0c16e7bb05997a
- SHA256: 99b157df16f8cbfe4535a44485c556a2de68dc77eb5e7663298d47e7ac9c82b0

## Secrets

### The people behind the scenes

On the title screen, hold **A + B** and press **Start**, then let go of all of them. Instead of the menu there is an empty purple page. After some seconds it says 裏方紹介, "the people behind the scenes", and then names come, one after the other. They are the people who made the game, with joke titles: the programmer is a "computer craftsman", and others are a ninja, a samurai, a dancing girl, a wicked magistrate or "just teasing".

Hold B to leave the page.

Confirmed: tried in the emulator.

### Other music on the title

Hold **Left + Down** from the moment you switch on until the title is there. It has another tune than usual.

Confirmed: tried in the emulator. We saw that the game chooses another number for the music; we did not listen to it.

### Switch the music off (controller 2)

Press **A or B on controller 2** at any time. The music stops. Press again and it comes back.

Confirmed: tried in the emulator.

### Move the picture (controller 2)

Choose a game, and wait at the board where the game asks you to start with A or go back with B. Hold a direction on **controller 2**. The picture moves by up to 5 dots, perhaps for televisions that cut off the edge.

This is from the code. It was tried in the emulator only in Shougi Meikan '92, which has the same code.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $A100, RESET $E100, IRQ $A21D.

Status: **read in the code and tried in MesenCE;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 14 $A4C7. New buttons in `$17` (controller 1) and `$18` (controller 2), held ones in `$19` and `$1A`. `$00` and `$01` are the controllers in the expansion port, which are added.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The credits

Start on the title goes to step $40 of the program. Bank 15 $DC54 looks at the held buttons `$19` there: without A or without B, $DC9A goes straight to the menu. With both, $DC60 goes on to $DCCE, which writes the credits column by column. $DC94 ends them when B is held, otherwise $DE27 does it at the end.

### The music of the title

Bank 15 $FD64 calls $C183 when the title appears. If Left and Down are both held, the music is number 6 instead of 1.

### Controller 2

- $E20F calls $C1AC in each frame: A or B, new on controller 2, changes between the music and number 7, silence.
- Bank 15 $F2FC (waiting at the board) calls $C1D1: the held directions of controller 2 change `$F4` and `$F6`.

[Shougi Meikan '92](shougi-meikan-92.md) has only the two things of controller 2.

Seen in MesenCE (1 January 2027): with A + B the steps $DC60 and $DCCE ran and the names were on the screen; with A alone, and with Start alone, the normal menu came. `$0600` was 6 with Left + Down and 1 without. A and B on controller 2 changed `$0600` from 2 to 7 and back; Up and Select did nothing.
