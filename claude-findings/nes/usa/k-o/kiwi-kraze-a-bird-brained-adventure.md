# Kiwi Kraze - A Bird-Brained Adventure! (U)

Kiwi Kraze - A Bird-Brained Adventure! (USA).nes

- MD5: 55a055b36291e944e6d7414b9836126f
- SHA1: 21c458b9a7192e0ca7b99778ab398cc02cd88a75
- SHA256: 8cfec9fe408039b68ac8a598197d4670ca74deecd09f70be892989102e429cf0

## Secrets

### Skip the first page

Not really a secret: when you switch on, the game shows a page with the names of the companies (KIWI KRAZE BY TAITO, PROGRAM, SOUND AND GRAPHICS BY SOFTWARE CREATIONS). After a **Reset** that page is left out.

1. Switch on and let the page come and go.
2. Press **Reset**. The game goes on without the page.

Confirmed: tried in the emulator.

### Stage skip (switched off)

The makers could skip a stage with **Select**. It is still in the program, but a setting in the cartridge switches it off, so it does not work on a normal cartridge.

Confirmed in the emulator: with that setting changed, Select goes to the next stage; without the change, it does nothing.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF00, IRQ $07FA.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $EE82. It reads only the controller of the player whose turn it is (`$04C8`). Each button has its own byte, in which bit 7 is now and bit 6 the time before: `$13` Right, `$14` Left, `$15` Down, `$16` Up, `$17` Start, `$18` Select, `$19` B, `$1A` A. Bank 7 $C4C3 looks only for Start during the demo.

### HELLO is a mark in the memory, not a name

Bank 5 $A426, called from bank 7 $FB88 at the start of the program, compares `$0300`-`$0305` with the table $A59C (HELLO). If it is **not** there (power-on), the page at $A447 is shown, and at its end $A58E writes HELLO into `$0300`. If it is there (Reset), the page is skipped and the program goes on at $A603. No name is typed in anywhere, and there is no hidden page.

To test: switch on, wait until the page is over: `$0300`-`$0305` = 12 0F 16 16 19 20. Press Reset: the page does not come.

Seen in MesenCE (26 December 2026): after Reset the game goes straight to TAITO PRESENTS.

### Stage skip

Bank 7 $C4A1 and bank 6 $931D read the ROM byte $FFF0, which is 0. If it were not 0, a new press of Select would jump to $FC1F and from there to the next stage.

Seen in MesenCE (1 January 2027): with the byte set to 1 in the emulator's memory, Select changed the stage number `$04` from 0 to 1 and the next stage began. Control with the original byte: `$04` stayed 0.

### Test screen that nothing calls

Bank 5 $A0C0 to $A192: A and B change the number of a picture (`$032B`), the directions move it, Select and Start mirror it. No call to it was found.
