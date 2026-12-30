# Super Mario Bros. 2 (U) (PRG1)

Super Mario Bros. 2 (USA) (Rev 1).nes

- MD5: 89102aa7cc7b5927cd7f2d6711333224
- SHA1: 0dde824764daba70217e6167d01f202fb1666cb0
- SHA256: 7aaaf89257b1653b70104c6ac1539eafa87b714d38a2f118eb419bf6f67f1559

Super Mario Bros. 2 (USA).nes

- MD5: 55f7030dc6173f2a0145a97f369f49f4
- SHA1: d3f8cfd7822c1cf634c2132009f877b44244850f
- SHA256: 41300bc4942a8a4f9b53148b404dd5cae3dd708ebdd9b617888d290a51a83e43

## Secrets

### Give up a life

Useful only when you are stuck.

1. Press **Start** to pause.
2. Hold exactly **Up + A + B** on **controller 2**.
3. Press **Start** again. You have lost a life and the level begins again.

Both versions of the game have it.

Confirmed: tried in the emulator with one version. The other version has the same code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EB94, RESET $FF50, IRQ $FFF0

Status: **from code; the pause code was run in MesenCE.**

Pad routine: bank 7 $F661, read until two readings agree. New $F5/$F6, held $F7/$F8.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: lose a life from the pause screen

Pause the game, then hold exactly **Up + A + B on controller 2**. The character dies at once, and the game carries on from there when you unpause.

The check is $E52A: $F8 must be $C8 and the player must not already be dying ($50 = 7). It calls $F714, the normal death routine. This is a way out if you are stuck.

Seen in MesenCE: the pause screen shows EXTRA LIFE 2. After the code and Start the character is dead, and the level begins again with EXTRA LIFE 1.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 0 $9B4D, $9C19 | Start | title and story |
| $E2E8, $E3A5 | Left, Right, A | character choice |
| $E49A, $E4EE, $E533 | Start | pause and unpause |
| $E71C, $E747 | Select, Start | continue or retry |
| $EAC8 | A | stops the slot machine |

### Version: PRG0

Same result: all 56 uses of the button variables are the same.
