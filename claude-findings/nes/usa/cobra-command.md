# Cobra Command (U)

Cobra Command (USA).nes

- MD5: 91df969334dc407a84e80cbcb04d73fe
- SHA1: 5975f04d8dce0455e458c0e9317e00a4a3e6d692
- SHA256: 968a5c389ef142ee3862a892112f72eb79d6048c5216be3188c2e93399784956

## Secrets

### 254 continues instead of 3

1. During the opening, while the helicopter flies in, hold **A + B + Left** on controller 2, and nothing else. Once is enough.
2. When the title screen comes, press **Start** on controller 1 and play.

Nothing on the screen tells you that it worked.

If you held A + B without Left for a moment, hold all three again on the title screen and keep them held while you press Start. Pressing them only on the title screen does nothing.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, PRG 8x16K, CHR 16x8K. NMI `$C749`, RESET `$C000`, IRQ `$C7D5`.
Status: **from code; the title screen code was run in MesenCE.**

Pad routine `$C45A`: raw `$00` (controller 1), `$01` (controller 2); `$0F` is what the game uses.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hold A + B + Left on controller 2: 254 continues

1. **During the opening, while the helicopter flies in**, hold **A + B + Left** on controller 2 (nothing else on that pad). Once is enough.
2. When the title screen comes, press **Start** on controller 1 and play as usual.

A normal game has 3 continues. This gives 254.

How it works:

- The opening (`$C267`) copies controller 2's buttons to `$0313`. The title screen (`$C2D5`) does it only if `$0313` is exactly A+B.
- `$C03A` starts the game with `$F3` = 4.
- The first pass of the game code (bank 3 `$802A`) checks `$0313`. If it is exactly `$C2` (A+B+Left), `$F3` becomes 255. `$0313` is then cleared.
- Each game over takes 1 from `$F3` (bank 3 `$81B8`, `$821E`). The continue screen offers another go unless `$F3` is 0 (`$9033`).

Nothing on screen confirms it; the continue screen does not show a count.

If A+B were down without Left for a moment, the opening remembers A+B and stops looking. Then hold all three again on the title screen
and keep them down while you press Start.

Seen in MesenCE: `$F3` becomes 255 as the first mission begins, and stays 4 without the code. Pressed only on the title screen it does nothing.

### Other checks

| Where | Input | Purpose |
|---|---|---|
| `$F884` | Start | title |
| `$C584` | Select | status screen |
| bank 3 `$9033` | Up/Down, Start | continue screen |

### Reset

No Reset trick. `$C000` always goes to the title, and it does not compare any leftover RAM.
