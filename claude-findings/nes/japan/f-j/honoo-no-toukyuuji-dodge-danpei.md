# Honoo no Toukyuuji - Dodge Danpei (J)

Honoo no Toukyuuji - Dodge Danpei (Japan).nes

- MD5: 16413b12c9ea406f4102cab7f5d09a2f
- SHA1: c263ccc83c46f57cf097692f5d92a88377d939c5
- SHA256: df8f6134dcc0789bd0dc2dd478dadf0927f4545647a8dfde22bc9fffe3576586

## Secrets

### See all scenes of the story

1. On the menu choose シナリオ モード (the second line), then つづき (the second line).
2. Enter the password **HEBE** and press **A**.

A blue page with SELECT and a number opens. **Up** and **Down** change the number from 00 to 19, and **A** (or **B** or **Start**) plays this scene of the story, with its music. After the scene you come back to the page. 19 and 18 are the last scenes of the game. **Select** leaves the page and starts the game anew.

The numbers use the letters A to F too: after 09 comes 0A, after 0F comes 10. So there are 26 scenes.

Confirmed: tried in the emulator.

## Technical details

Mapper 69, 8x16K PRG, 32x8K CHR. NMI $E4AE, RESET $F767, IRQ $E47A.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $E530, controller 1 only. Held buttons in `$69`, new ones in `$6B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The password HEBE

The password has four letters, in `$0270` to `$0273` (A = 0 to Z = 25). Bank 6 $AFD7 compares them with ten words at bank 5 $ABE2 and puts the number of the word in `$0274`. The first nine go on with the story at nine places (table at bank 7 $FB45): APTW, YNXF, KHNC, QEVN, BWZT, FUHF, KCQG, GZTP, NXRD. The tenth is HEBE: bank 7 $F8F0 then goes to $FBAE, the page with the scenes. `$020B` is its number (0 to $19), and the table at $FD74 gives the scene. Select ($FD5C) goes to $F767, the start of the program.

Seen in MesenCE (1 January 2027): HEBE: the page came, 00 and 19 played scenes, 18 too, and after scene 00 the page came back. Select: the game began anew. Controls: HEBF was refused; FUHF gave `$0274` = 5 and NXRD 8, and the story went on.

The other uses of the buttons are ordinary: the title, menus, choosing the players, the texts. Controller 2 is not read. Reset looks at no buttons.
