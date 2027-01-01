# Bakushou! Star Monomane Shitennou (J)

Bakushou! Star Monomane Shitennou (Japan).nes

- MD5: 9d0b7823b54007da76c0f0dd1daeb7a4
- SHA1: b3edeca2dca85b375ae49c68281e728675bd9220
- SHA256: 2c1c8f5032e3398bf2215602eb117ca9bc7d80204caa1b7d8468f9f2982e772a

## Secrets

### Parade of the pictures

1. Hold **A + B + Up + Left** on controller 1 while you switch the console on or press **Reset**, and keep holding until the first screen appears.
2. A hidden show starts: all the characters of the game slide past, one after another.
3. **Start** ends it, and the game goes on as usual.

You can also wait: when nobody presses Start on the title screen for about 4 seconds, the game looks at the buttons again.

Confirmed: tried in the emulator.

### End the game at once

1. When the menu of a player is open in the game, hold **Select** for a moment.
2. Keep it held and press **Start**.

あわやごてんに ぜんいん しゅうごう: everyone must come to the Awaya palace. The points of all players are added up and the game is over.

Confirmed: tried in the emulator. Start without Select did not do it.

### Start in the middle of a game

1. Hold **Left and Right together** on controller 1 during the opening show, and press **Start**.
2. Start a game as usual.

The four players begin with other values, and in another town. A normal controller cannot press Left and Right at once, so this was a switch for the makers.

Confirmed: tried in the emulator, which allows the two buttons. Without them the game began at its normal place. What all the values mean was not worked out.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C986, RESET $C8AB, IRQ $C9BC.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $CD31. `$50` / `$52` = new buttons of controller 1 / 2, `$51` / `$53` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden screen

When bit 7 of `$06C6` is set (bank 5 $8502 sets it) hold **A + B + Up + Left** ($CA): bank 7 $C972 goes to bank 5 $8732, a screen of its own. What it shows was not worked out.

Tried in MesenCE (26 December 2026) without success: the four buttons with Start or A on the menu of the players did nothing. `$06C6` was $10 and $40 there, so bit 7 was not set; it belongs to another moment.

### Other places with more than one button

- bank 7 $C972: `lda 51; and #CA; eor #CA; bne C97D; jsr 8732; jsr 85AF; jmp C986; jsr 8000` (A + B + Up + Left)
- bank 7 $CA15: `lda 51; and #20; beq CA24; lda 50; and #10; beq CA24; jsr F6EC; lda 51`
- bank 5 $97E7: `lda 21; cmp #06; beq 97C9; bcc 97C9; jsr A1A3; rts; lda 06C1; asl` (Down + Left)
- bank 5 $9849: `lda 21; cmp #06; beq 9824; bcc 9824; jsr A1A3; rts; lda #02; sta 20` (Down + Left)
- bank 5 $991E: `lda 21; cmp #06; beq 98D7; bcc 98D7; inc 20; lda 20; cmp #04; beq 98BC` (Down + Left)
- bank 5 $9977: `lda 21; cmp #06; beq 9952; bcc 9952; jsr A1A3; rts; lda #01; sta 20` (Down + Left)
- bank 5 $A0E3: `lda 21; cmp #06; beq A0B4; bcc A0B4; rts; jsr CBA7; sta 20; lda #06` (Down + Left)
- bank 5 $A704: `lda 21; cmp #06; bne A6B7; ldy #01; sty 20; jsr DEE7; tya; asl` (Down + Left)
- bank 7 $DF10: `lda 21; cmp #16; bne DEF1; lda 23; sta 20; lda 24; sta 21; rts` (Start + Down + Left)

### Read again in the code (26 December 2026)

When bit 7 of `$06C6` is set:

- **At power-on and Reset**: $C94B sets it, right after the first screen is prepared. $C953 then waits for one frame and comes to $C96B. So the buttons must be held from the start.
- On the title (bank 5 $84E0): 256 frames without Start set it at $8502 and jump to $C953 again.

At $C96B `$51` (held buttons) must have A, B, Up and Left; other buttons do not matter. Then $8732 runs, and after it (or without the buttons) $85AF, the normal show before the title, which clears `$06C6` ($85AB). Start on the title sets `$06C6` to $40: this is the value that was seen in the menu, far too late.

The hidden screen $8732: two loops, `$31` = 1 to 8 inside `$30` = 1 to 4. Each round moves one picture (number in `$28`) from the right to the middle in steps of 2 ($876D), waits up to 256 frames ($878F) and moves it out. `$50` & $10 (Start) ends it at $87B4.

The same four buttons are also looked at in the pad routine itself, in every frame ($CD49): while they are held, `$06F2` changes between 0 and 1. $E36A uses it to choose between two ways to start a sound (bank 6 $8006 or $800C). What one hears was not worked out.

To test: hold A + B + Up + Left from Reset: `$30` = 1 and `$31` counts from 1 to 8.

Seen in MesenCE (26 December 2026): the four buttons held from power-on: `$30` = 1 and big figures passed by one after another in front of a meadow.

### Select + Start, and Left + Right

- Bank 7 $CA0E, in the menus: `$0700` = $20 (Select was held the time before), `$51` has Select and `$50` has Start: $F6EC sets `$06C6` to $40, shows the text at bank 5 $873F and jumps to $C953, which goes to the last scene ($E633). Nothing else calls $F6EC.
- Bank 5 $8388, when the game prepares its memory before the title: `$51` AND $03 = $03 (Left + Right) copies 128 bytes from $83C0 to `$77` on (32 for each player) and 160 bytes from $8440 to `$0571` on, and sets `$06CC` = 6.
- Bank 7 $EBFA: the same two buttons slow a counter down (every 16 frames instead of every 4). Not tried.

Seen in MesenCE (31 December 2026): Select held, then Start in the menu of the first player: $F6EC ran, the text came, then the tables of points and the total. Control run with Start alone: $F6EC did not run and the dice menu stayed. Left + Right held with Start in the opening show: `$06CC` = 6, `$77` = $23, and the first player stood in another place of the map. Control run: `$06CC` = 0, `$77` = 1.
