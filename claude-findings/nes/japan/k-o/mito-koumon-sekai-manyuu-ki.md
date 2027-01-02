# Mito Koumon - Sekai Manyuu Ki (J)

Mito Koumon - Sekai Manyuu Ki (Japan).nes

- MD5: 4e29c31571ad3baa299383941224700b
- SHA1: 928f9d938d68f76684a5ba931734511361b3c22b
- SHA256: 5e87111e195773bae72b11b94075ec1113167378b0d19b4470afb52ead52371c

## Secrets

### Leave the password page

On the title choose **CONTINUE**, and the page for the password opens. Press **A** on **controller 2**, and you are back at the title. With controller 1 we found no button that does this.

Confirmed: tried in the emulator. A on controller 1 only writes another letter.

## Technical details

Mapper 67, 8x16K PRG, 16x8K CHR. NMI $C0DF, RESET $C000, IRQ $C15B.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $CF50. New buttons in `$0F` (controller 1) and `$10` (controller 2), held ones in `$11`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The password page

Bank 3 $A92E: A or B of controller 1 writes, the D-pad changes the letter, and A of controller 2 ($A93D) adds 1 to `$1A`. The main loop (bank 7 $C07A) then goes to $C091, which adds 1 to the chapter `$7C`. On this page `$7C` is $FF (bank 3 $AC7C), so it becomes 0, the title.

Seen in MesenCE (1 January 2027): `$7C` went from $FF to 0 and the title came back. With A on controller 1 instead, `$7C` stayed $FF.

Left over: A on controller 2 is also tested at bank 6 $B668 and bank 7 $DA28, but what it did was taken out of the program. The other uses of the buttons are ordinary.
