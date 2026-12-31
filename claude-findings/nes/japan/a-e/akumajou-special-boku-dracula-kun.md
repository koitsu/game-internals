# Akumajou Special - Boku Dracula Kun (J)

Akumajou Special - Boku Dracula-kun (Japan).nes

- MD5: 658693554bef354a3e2811e5b259cbcd
- SHA1: 8c25c42c514cf3a0d034239418815e234fb23ba4
- SHA256: 69e077fe6d830d3deefc8e0ab2b732d3f1a0550bc6f65555ac640d0c5f6b2efc

## Secrets

### A joke for people who try the Konami code

1. Wait for the title screen at the end of the opening. (Start skips the opening.)
2. Press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**. A sound plays.
3. Press **Start**.
4. The screen turns black and shows only this line:

> ざんねんでした。 なにもないよ〜ん!

It means "Too bad. There's nothing here!" After that only **Reset** gets you out.

Confirmed: tried in the emulator.

## Technical details

Mapper 23, 8x16K PRG, 16x8K CHR. NMI $FCFA, RESET $FC98, IRQ $FDE1.

Status: **from code; the code was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $FEE6. `$F8` new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: the famous Konami code gives you a joke

**On the title screen, at the end of the opening, press Up, Up, Down, Down, Left, Right, Left, Right, B, A. Then go on with
Start.**

Bank 4 $BF23 compares each press with the list at $BF18 (08 08 04 04 02 01 02 01 40 80). A wrong press starts the list again.
After the last one a sound plays and `$07DD` becomes 1.

The next screen should be the menu. With `$07DD` = 1, bank 7 $C446 draws text number 7 instead (bank 5 $A9FF):

> ざんねんでした。 なにもないよ〜ん!

"Too bad. There's nothing here!" The code then stays in that branch and never reads the pad again, so only Reset gets you out.

Seen in MesenCE: after the code and Start the screen is black with only this line. Start, Down and A do nothing. Without the code the start menu appears.
Start may be used to skip the opening first.

### Other checks

| Where | What it does |
|---|---|
| Bank 4 $BAAA | Opening: Start skips it |
| Bank 5 $B0F8 | Menu: Up, Down, A |
| Bank 5 $B142 | Game over or continue: Up, Down, Start |

The password screen has only its normal buttons. I did not find a special password.
