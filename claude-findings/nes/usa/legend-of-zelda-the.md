# Legend of Zelda, The (U) (PRG1)

Legend of Zelda, The (USA) (Rev 1).nes

- MD5: 614fb3085826e62f3be3a3fe0b931689
- SHA1: 4671517d72d09799403f6c672cd2b395933e926e
- SHA256: 44e33dc0a6fb663b98908ea761b33bbd77ca5092f25c624b10bf2a97e5406a5a

## Secrets

### Start with the second quest

1. Register a new file with the name **ZELDA**. More letters after it do no harm.
2. The file is shown with a sword, the mark of the second quest.

Confirmed: tried in the emulator.

### Save without dying

1. Press **Start** to open the item screen.
2. Hold **Up + A** on **controller 2**.
3. The screen CONTINUE / SAVE / RETRY appears.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, CHR RAM. NMI $E484, RESET $FF50.

Status: **from code; both secrets were run in MesenCE.**

Pad routine: $E62D. `$F8`/`$F9` new, `$FA`/`$FB` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: name that starts the second quest

Register a new file with the name **ZELDA**. When you leave the registration screen, the game compares the first five letters with
the table at bank 2 $9EEB. If they match, it stores 1 as the file's quest number ($9F6A), so the file begins with the second quest.
Only the first five letters count, so ZELDA followed by other letters works too.

Seen in MesenCE: the new file is shown with a sword, the mark of the second quest, and the game starts.

### Secret: save without dying

Open the item screen with Start, then hold **Up + A on controller 2** (bank 5 $80DA). The game goes to the same
CONTINUE / SAVE / RETRY screen as after losing all your hearts.

Seen in MesenCE: the CONTINUE / SAVE / RETRY screen appears.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $EC36 | Select | pause without the item screen |
| $EC71 | Start | item screen |
| Bank 2 $A59A, $9FC5 | Select, Start | file select and registration |

### Reset

No button check and no Reset counter.
