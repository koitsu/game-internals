# Ultraman Club - Kaijuu Daikessen!! (J)

Ultraman Club - Kaijuu Daikessen!! (Japan).nes

- MD5: 04c2a2127ac1912eef687ef984a60c5d
- SHA1: dae6de86ab4df467db323bde16d4e2c8810cc4a4
- SHA256: f78fef3229f8a4a6241d40c76b7138e90231123505bdd5dbc70a234a73bcce71

## Secrets

### Stage select

On the title screen (PUSH START), hold **A** or **B** on controller 2 and press a direction on controller 2. A sound tells you that it worked. Then press **Start** on controller 1.

| Direction on controller 2 | Start at |
|---|---|
| Up | stage 2 |
| Right | stage 3 |
| Down | stage 4 |
| Left | stage 5 |

The story comes first as usual; Start skips it. If you wait too long on the title, the choice is forgotten and you must do it again.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E2CC, RESET $FE00, IRQ $E458.

Status: **read in the code and tried in MesenCE** (stages 2, 3 and 5; stage 4 is from code).

The controllers are read at bank 7 `$E573`: `$21`, `$22` held, `$29`, `$2A` new (controllers 1 and 2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage select

- Bank 5 `$AB1C`, in the loop of the title: `$22` (controller 2 held) AND `$C0`, then `$2A` (controller 2 new): Up = 1, Right = 2, Down = 3, Left = 4 into `$1D`, and sound `$23`.
- `$1D` is the number of the stage (0 = stage 1). Bank 7 `$D39D` takes the stage's data from the table at `$D4EE`.
- `$AB79` clears `$1D` when the title goes on to the demo.
- MesenCE: STAGE 2, STAGE 3 and STAGE 5 came; without the code STAGE 1.
