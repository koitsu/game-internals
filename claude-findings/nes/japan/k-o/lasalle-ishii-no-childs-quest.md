# Lasalle Ishii no Child's Quest (J)

Lasalle Ishii no Child's Quest (Japan).nes

- MD5: d2c082009d43bc465b93591cf1d64d27
- SHA1: 2e871f949a2b4bdf18125265c966728094ab433e
- SHA256: b7f8ac2332d787385e1651fc03ad8d858be2491505bf8be5ab5c379cd1ab97fb

## Secrets

### The password of the makers

1. Choose CONTINUE.
2. Enter the name **ゆうゆ゜** (the small circle is the fourth sign), then おわる.
3. On the password screen choose **いく** four times, so that the first four places stay empty.
4. Enter **たいみそ**. Do not choose おわる.
5. Hold **Up on controller 2** and press one of these:

| Button | What happens |
|---|---|
| **Start** on controller 1 | the game continues with a prepared state |
| **A** on controller 2 | the scene with the three waving singers from the end |
| **B** on controller 2 | the closing story, up to the text that the Childs became big stars thanks to you |

Confirmed: tried in the emulator.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $FDA9, RESET $FD42, IRQ $FD42.

Status: **read in the code; tried in MesenCE.**

The bits of each controller are spread over single bytes: `$30`-`$3F` controller 1, `$40`-`$4F` controller 2, two bytes (pressed, held) for each of Right, Left, Down, Up, Start, Select, B, A.

### Code

- 2:$8332 (runs at $A332), called on the password screen: name `$0560` = 44 22 44 10, password `$05C0` = 41 41 41 41 (empty) and `$05C4` = 1E 01 3D 18.
- Then `$47` (Up held on controller 2) must be set. `$4E` (A on controller 2) returns 2, `$4C` (B on controller 2) returns 3, `$38` (Start on controller 1) fills the state: `$0565` and `$0567` = FF, `$056A`-`$056C` = 07, `$05B1` and `$05A0`-`$05A5` = 01, `$0570`-`$0572` = 0F 1F 03, `$0580`-`$058B` = 01, `$0401` = 05.
- 1:$B395 compares six letters at `$0458` with ちくわのあな. This is a question in the story, not a secret.

### Seen in MesenCE

Name and password were entered with the controller; all three buttons were tried. `$0567` = FF after Start, then the building.
