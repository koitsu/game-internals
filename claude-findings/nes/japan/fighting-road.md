# Fighting Road (J)

Fighting Road (Japan).nes

- MD5: c3f9862e4af5669f3a7fde05b20eb718
- SHA1: eb799a1c0451f2030c0229cbe919505e46c6cbaf
- SHA256: 50aeb2a28992d5dceb83aa72f922875773f678fd82cc32964437b3ef2c2396c5

## Secrets

### Test mode

A screen of the makers: FIGHTING ROAD TEST MODE BY SADAMOTO. You can play the music and look at the figures of the players and enemies.

1. On controller 1, hold **A + B** (no other button).
2. Keep holding and switch the console on, or press **Reset**. Hold until the screen appears.

In the test mode: **Select** goes to the next field (BGM, PLR, EM0 to EM3). **Right** adds 1 and **Left** takes 1 away; **Down** adds 16 and **Up** takes 16 away. **A** or **B** plays or shows what you chose. **Start** restarts the game.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C08F, RESET $FFE0, IRQ $C25A.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C298. Buttons in `$04`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: test mode

The start-up code reads the controllers at bank 7 $C07E and then does `lda $06; cmp #$C0; beq; jmp $CB63` (normal game) or `jmp $FAD3`. `$06` is controller 1, held; $C0 is A + B. $FAD3 draws the text at $FCFC (FIGHTING ROAD TEST MODE BY SADAMOTO) and runs the loop at $FB3D. `$0756` is the field (0 to 5), `$0750` to `$0755` are the values.

### The words DEBUG MODE

DEBUG MODE at bank 7 $E744 is one of a list of words (BEAUTIFUL, EXCITING, FANTASTIC, GREAT, TO LAST ...). How it is chosen was not read.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG, TEST MODE. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): FIGHTING ROAD TEST MODE BY SADAMOTO opened, with BGM, PLR, END, EN1, EN2 and EN3. `$06` was 0 when read.
