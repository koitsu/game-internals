# Jurassic Park (U)

Jurassic Park (USA).nes

- MD5: 8350185503200f57dc976ab52be5c894
- SHA1: 0d60520494d1a8451167ef37d528460cf0e8b053
- SHA256: af8d1864e5f1101cc29c2222e3d6d0b69183df3686402b843e150d604d5ff3d2

## Secrets

### Skip levels

1. On the title screen press **Down, Right, Left** four times in a row on controller 1: **Down, Right, Left, Down, Right, Left, Down, Right, Left, Down, Right, Left**. A sound plays.
2. Start the game.
3. To finish a level at once, press **Start** to pause and then **Select**.

After a wrong button start again. The marker in the menu moves while you type; that does no harm. The code stays on until you press Reset or switch off.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CBAD, RESET $E4FE.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $C26D. `$67`/`$68` held, `$69`/`$6A` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: skip levels

**On the title screen press Down, Right, Left four times in a row, on controller 1:**

Down, Right, Left, Down, Right, Left, Down, Right, Left, Down, Right, Left

$8227 (bank 6) compares each press with the table at $824D (04 01 02, four times). After the twelfth press a sound plays
(`$039D` = $24) and `$0375` becomes 1. A wrong button starts the sequence over.

**Then, in the game, press Start to pause and Select to finish the level.**

Three places check this, one for each kind of level: $E2AD (bank 7), $956E and $9B6C (bank 6). They write $10 to `$0775`,
the value for a finished level, so the game goes on to the next part.

- `$0375` is only cleared at RESET, so the code works until you switch the console off or press Reset.
- Down also moves the cursor in the title menu while you type. That does no harm.

Seen in MesenCE: with the code, Start and Select in level 1 go straight to the triceratops stage. Without it Select does nothing.

### Other checks

| Where | What it does |
|---|---|
| $8385 (bank 6) | Title menu: players, music and so on |
| $A4E8 (bank 4) | Start skips the pictures |

### Reset

No signature, no button check, no Reset counter.
