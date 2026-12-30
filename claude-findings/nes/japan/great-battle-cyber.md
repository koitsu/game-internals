# Great Battle Cyber (J)

Great Battle Cyber (Japan).nes

- MD5: 82c04638bfb86f9864db250f5f1d2b3f
- SHA1: fb78594179a810ed5d1259cc908961562c133b35
- SHA256: f5e425039d6f76cc6b4e8c3e62fabcad72f5161c9d658da32846e3e2b5d15b95

## Secrets

### 10 lives

1. On the title screen (START / CONTINUE) press **B, Left, Left, Up, Down, A, Right, Up**.
2. A sound tells you if the code was right. You start with 10 lives instead of 3.

Confirmed: tried in the emulator.

### Start at stage 15

These are the last places of the game.

1. On the title screen (START / CONTINUE) press **Up, Down, B, Right, Down, Up, Up, B**.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $F6B5, RESET $FE20, IRQ $F2E2.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $ED86. `$1A`; new `$1E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secrets: two codes with eight buttons

The game records eight presses in `$04A0` and compares them with two codes (bank 2 $BCF8, table $BD36):

| Code | What you get |
|---|---|
| **B, Left, Left, Up, Down, A, Right, Up** | **10 lives** (`$0506`) |
| **Up, Down, B, Right, Down, Up, Up, B** | start at **stage 15** (`$0500` = $0F), the last places of the game |

Sound $98 says the code was right, $A2 says it was wrong. The recording is made on one of the first screens (title or options); I did not find out which one, or which button starts the comparison.

Seen in MesenCE (26 December 2026): the codes are entered on the **title screen** (START / CONTINUE). With the first code `$0506` is 10 instead of 3. The second code was not tried.

Seen in MesenCE (26 December 2026): the code sets `$0506` = 10 (hex) and the story text of the late part appears.
