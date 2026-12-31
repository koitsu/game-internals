# Dragon Fighter (U)

Dragon Fighter (USA).nes

- MD5: 972dd5913984add4fff2c32a89f3e8a5
- SHA1: c0210e83e9b58b5700495e9d20c2dc376beb3e11
- SHA256: ad061c85d18932abaff6ef4320a6ae150a36e5bc7ee17a45887b46883fbc6666

## Secrets

The title does not take codes at once. First wait for **PUSH START** and press any button one time, then wait about two seconds. The steps below include this.

### Sound test

1. When the title shows PUSH START, press **A** and wait about two seconds.
2. Hold **A + B** and press **Start**. The SOUND TEST MODE opens.

Confirmed: tried in the emulator.

### Stage select

1. When the title appears, hold **A + B** on controller 1. Keep holding for about 35 seconds, until you hear a sound. Then let go.
2. Hold the button for the stage on controller 2:

| Hold on controller 2 | Stage |
|---|---|
| nothing, or **Right** | 1 |
| **Left** | 2 |
| **Down** | 3 |
| **Up** | 4 |
| **B** | 5 |
| **A** | 6 |

3. Press **Start** on controller 1.

Confirmed: tried in the emulator with stages 3, 4 and 6.

### Harder game

1. When the title shows PUSH START, press **A** and wait about two seconds.
2. Press **A, A, A, A, B, B, B, B, A, B, A, B, A, B, A, B** on controller 1. The small text at the bottom turns from blue to red when the code is right.
3. Press **Start**.

The shots of many enemies fly much faster (2.5 instead of 1.5 pixels per frame), and defeated enemies never leave an item.

Confirmed: tried in the emulator. The faster shots were seen in stage 3; the missing items were tested in the Japanese version, which has the same code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C103, RESET $C000, IRQ $C000.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C7A7. held `$06`/`$07`, new `$04`/`$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: sound test

On the title screen **hold A+B and press Start** (bank 5 $8F0F). The **SOUND TEST MODE** opens (text at bank 5 $9579).

### Secret 2: stage select

1. When the title screen appears, **hold A+B on controller 1 and keep holding**. After about 30 seconds the game sets `$34` = $C0 and plays a sound ($8F3F; the exact time depends on the counter `$3E`/`$3F`). Let go of the buttons then.
2. **Hold a button on controller 2 and press Start** on controller 1 ($8F1D, table $8FD4): Right or nothing = stage 1, Left = 2, Down = 3, Up = 4, B = 5, A = 6.

The text OBJ TEST MODE is still in the ROM (bank 5 $956B), but the buttons that open that screen in the [Japanese version](../../japan/a-e/dragon-fighter.md) are gone.

### Secret 3: harder game

Bank 5 $8F5F compares every new press on the title with the table $8F81 (counter `$7A`); after 16 right presses `$7B` = 1. What the flag does is described for the [Japanese version](../../japan/a-e/dragon-fighter.md).

### Tests

Seen in MesenCE (26 December 2026):

- After power-on the title with PUSH START is another state (`$02` = $0D), which does not read the codes. A press there leads to `$02` = $0C, where $8ED7 reads them. The same buttons without this first press did nothing.
- A or Start, then A + B and Start: SOUND TEST MODE.
- A + B held for 2000 frames from the title on: `$34` = $C0. Then Down, Up and A on controller 2 with Start began stages 3, 4 and 6. The hold must not be broken: letting go before the sound starts the count of 1792 frames again.
- The 16 presses: `$7B` = 1 and red text. In stage 3 all 41 shots used line 4 of the speed table with the code, and all 5 used line 2 without it.
