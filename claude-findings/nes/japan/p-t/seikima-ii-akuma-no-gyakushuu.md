# Seikima II - Akuma no Gyakushuu! (J)

Seikima II - Akuma no Gyakushuu! (Japan).nes

- MD5: d5a41915be3ec42f90a0bbf439b5af6b
- SHA1: 9ae505ab08c49c394a522f4c7695e891579321ad
- SHA256: f859daad8660e44968c057c48a8c71274235ed974d444595d1ff19c3211df982

## Secrets

### Stage select

1. On the title screen press **B, A, A, B, A, A, B, A, A, A, B, A, B**.
2. A zone number appears at once at the bottom.
3. **A** raises it, **B** lowers it (1 to 5).
4. Press **Start** to begin there.

Confirmed: tried in the emulator.

### Continue

1. On the title screen hold **A + B** on controller 2.
2. Press **Start** on controller 1. The game begins at the stage it has kept, instead of the first one.

Confirmed in the emulator. (The saved stage was set there by hand.) Reset clears it, so use it right after Game Over.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $85D0, RESET $8004, IRQ $86C3.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $879E. `$26` (1), `$27` (2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: stage select

On the title screen press **B, A, A, B, A, A, B, A, A, A, B, A, B**, then **Start** (bank 0 $8176, table $8191). A number appears: **A** raises it, **B** lowers it, 1 to 5, and **Start** begins there (`$09`, $821E).

### Secret 2: continue

On the title screen hold **A + B on controller 2** and press **Start** on controller 1 ($81DF). The game begins at the stage kept in `$0109` instead of the first one.

Seen in MesenCE (26 December 2026): the zone number appears right after the last button, without Start. Two presses of A raised it to 3 and the game began at ZONE 3.

Seen in MesenCE (26 December 2026): with the saved stage `` set to 3 by hand, A + B on controller 2 and Start began at a later stage (`` = 3). Without A + B the first stage began. Reset clears ``.
