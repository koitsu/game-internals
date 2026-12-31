# Shadow of the Ninja (U)

Shadow of the Ninja (USA).nes

- MD5: 50cf3418888625c9ac4b18e9c9227f5d
- SHA1: 065a46396ab9360daaa64bf1f478f1c9de27ebbd
- SHA256: e3aa0b3fcc09483adb2bb41bfe527fc6f4d09a1cb632f5d3e20a3dcf2fa868c5

## Secrets

### Area select, invincibility and music test

1. Get to the title screen that shows **1PLAYER / 2PLAYERS**. The very first title screen does not work: wait for the opening to begin and press **Start**.
2. On controller 1 press **A, A, A, A, B, B, B, B, A, B, A, B, A, B, A, B**. Let go of each button before the next. A sound plays when it is right. After a mistake start again.
3. Hold the buttons for the place where you want to start:

| Place | Controller 1 | Controller 2 |
|---|---|---|
| 1 (normal start) | nothing | nothing |
| 2 | nothing | **B** |
| 3 | nothing | **A** |
| 4 | nothing | **A + B** |
| 5 | **B** | nothing |
| 6 | **B** | **B** |
| 7 | **B** | **A** |
| 8 | **B** | **A + B** |
| 9 | **A** | nothing |
| 10 | **A** | **B** |
| 11 | **A** | **A** |
| 12 | **A** | **A + B** |
| 13 | **A + B** | nothing |
| 14 | **A + B** | **B** |
| 15 | **A + B** | **A** |
| music test | **A + B** | **A + B** |

4. To be **invincible**, also hold **Down** on controller 2.
5. Press **Start** on controller 1.

Confirmed in the emulator: the code, places 3 and 5, and the invincibility. The other places and the music test come from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E12D, RESET $E000, IRQ $E3CD.
Status: **from code; the title screen code and the invincibility were run in MesenCE.**

Pad routine: bank 7 $F6C6. New presses in $04/$05, held buttons in $06/$07 (controller 1/2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: area select and invincibility

**Step 1.** On the title screen (state $31, code $F8DD), press on controller 1:

**A A A A B B B B A B A B A B A B**

The list is at $F4A5. Press one button at a time and let go in between: the held buttons must match exactly, and any mistake starts the code over. A sound plays and $42 is set.

**Step 2.** Hold the buttons for the area you want, then press **Start on controller 1** ($F92E).

The area number is made from four buttons: controller 1 A = 8, controller 1 B = 4, controller 2 A = 2, controller 2 B = 1. Add up the ones you hold.

| Total | Hold | Starts at |
|---|---|---|
| 0 | nothing | area 1, first part |
| 1 | P2 B | second part |
| 2 | P2 A | third part |
| 3 | P2 A + B | fourth part |
| 4 to 14 | the matching sum | the following parts, in game order |
| 15 | A + B on both | **BGM TEST**, a music test (state $9E) |

The table is at $F963. The 15 parts carry consecutive name texts ($69-$77), which is how the order is known.

**Invincibility:** also hold **Down on controller 2** while pressing Start ($F949, sets $C0). At $DCCE the game then skips subtracting damage.

$C0 is cleared by a reset or a restart from the title code ($E077).

Seen in MesenCE: `$42` is set after the 16 presses. Holding A on controller 2 begins at another place than normal, and so does B on controller 1. With Down on controller 2
`$C0` is set, and the energy bar stays full while enemies keep hitting. Without it the same fight ends in GAME OVER.

The code works only on the title screen that shows **1PLAYER / 2PLAYERS**. The first title screen has no such lines: wait for the opening
to begin and press Start.

### Other checks

| Where | What |
|---|---|
| $F8EF | Select on the title: one or two players |
| $F4FF, $F5C0 | Continue and option screens: Start and Select |

### Reset

No reset counter and no reset trick found.
