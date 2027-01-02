# Mappy (J)

Mappy (Japan).nes

- MD5: 9b805ec23480a676dc6538b5a927d7cd
- SHA1: b808a6a7aee80097406c5fba7867018b7748d36e
- SHA256: 55c329a225849af40c4b839ff59ea977f640124e4df08c467131126d483e6725

## Secrets

### Enemies that do nothing: switched off

The makers could switch the danger off: with **A** or **B** on the title, a letter **N** came above "1 PLAYER", and the enemies could not catch Mappy. In the game that was sold this part of the program is never reached, so you cannot use it. In the emulator it worked after we had changed the game itself.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C2EF, RESET $C031, IRQ $C304.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 0 $C1C9. Each press is pushed into a variable of its own, the newest in bit 0: `$22` A or B, `$24` Select, `$25` Start. `$26` is the direction. `$10` and `$11` are used only for a moment.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The switched-off option

The title calls $D73E for Select (1 or 2 players, `$4A`). It ends with a jump at $D75F to $D77A. Right behind it, at $D762, stands code that nothing calls: A or B changes `$2E` and draws one of two pictures. $E0BB skips the test for a hit when `$2E` is not 0.

Seen in MesenCE (1 January 2027): with the jump at $D75F changed to $D762, A on the title set `$2E` = 1 and drew the N. Mappy then stood still at a wall with an enemy on him for about 1,800 frames and lost no life. Without the change `$2E` stayed 0 and the game was over in that time.

The other uses are ordinary: Start for the pause ($C220), Select and Start after the demo or the game over ($FFCB, $FFD3, $CAEA). $C0AB and $C0B5 test Select during the game and the pause, but the instructions behind the tests were taken out, so it does nothing. Reset looks at no buttons.
