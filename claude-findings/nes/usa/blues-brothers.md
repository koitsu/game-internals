# The Blues Brothers (U)

Blues Brothers, The (USA).nes

- MD5: 779a93bef2a3e5a12454cc3e66cb1771
- SHA1: 4b5835a98735a2d2233aa9be5b1c85e21b940c80
- SHA256: 5acf36686c8800821a19aa9a9b24f265b4a76e9ce2a4e09660e3e1bdc8773507

## Secrets

### Stage skip

You need both controllers.

1. Switch the console on. On the first screen (the copyright text) hold all of these:
   - controller 1: **A + B + Select + Start + Up + Right**
   - controller 2: **A + B + Select + Start + Down + Left**
2. Start the game.
3. During play press **A + B + Select + Start** together on either controller. The text "NOT BAD BUT YOU AIN'T SEEN NOTHIN' YET!" appears and the next chapter begins.

You can repeat step 3 as often as you like. The trick even stays after a Reset.

Confirmed: tried in the emulator, up to chapter 4.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FC33, RESET $F499, IRQ $F499.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 6 $B63E. Buttons in `$73`, `$74`, `$2E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage skip on two controllers

Bank 6 $B61E wants an unusual state: controller 1 with **A + B + Select + Start + Up + Right** (`$73` = $F9) and controller 2 with **A + B + Select + Start + Down + Left** ($F6). Then `$82` is set.

From then on **A + B + Select + Start** together (either controller, bank 5 $BF0F) raises the stage number `$37` by 1 and starts the next stage. `$82` is even kept over a reset ($BE70).

Seen in MesenCE (26 December 2026): hold all the buttons on the first screen (the copyright text) after power-on; `$82` becomes $F6. In play, A + B + Select + Start together then show "NOT BAD BUT YOU AIN'T SEEN NOTHIN' YET!" and the next chapter begins. This worked again and again, up to chapter 4. Without the first step the four buttons do nothing. Both combinations need opposite directions only on **different** controllers, so normal pads can do it.

### Other places with more than one button

- bank 6 $B61E: `lda 73; cmp #F9; bne B62C; lda 74; cmp #F6; bne B62C; sta 82; rts` (A + B + Select + Start + Up + Right)
- bank 6 $B624: `lda 74; cmp #F6; bne B62C; sta 82; rts; lda #01; sta 4016; lsr` (A + B + Select + Start + Down + Left)
