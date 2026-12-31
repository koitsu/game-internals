# BreakThru (U)

BreakThru (USA).nes

- MD5: 66a3579e1a3783db3938c01a06b818f5
- SHA1: cb6867cfc0316606c49f5aa7d9eb0ccd410ba153
- SHA256: dd6a56e24a48a44fc56e76c724216dae37c809df80effbc7932a310abd109e20

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The game looks for **A + B** on controller 2 on the title screen, but it does nothing any more.

After a game over, the title menu has a third line for continuing. That is normal.

## Technical details

Mapper 1, PRG 8x16K, CHR 16x8K. NMI `$C58F`, RESET `$C000`, IRQ `$C000`.
Status: **from code, not yet run.**

Pad routine near `$C8B9`-`$C929`. Held `$7B` (pad 1) / `$7C` (pad 2), new `$81` / `$82`.
Bits are reversed: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no working secret codes found

### Remains of a removed controller 2 cheat

The title screen loop checks whether **A and B are held on controller 2** (`$CE78`-`$CE86`).
If so it stores a value in `$39`; after the title, `$CA62` sets `$0117` = 1 when `$39` is not 0.

It cannot do anything in this ROM, for two separate reasons:

- The value stored is 0 (`lda #$00 / sta $39`), and `$39` was already 0.
- Nothing in any bank reads `$0117`.

What it used to do is not in the code.

### Other checks

| Where | What |
|---|---|
| `$CE90`, `$CE9F` | title: Select moves, Start begins |
| `$CF72`, `$CF84` | text screens |
| `$D1AD` | wait for any button |
| `$C631` | Start ends the demo |
| `$D893` | pause |
| `$D66E`, `$D675` | gameplay input, by current player |

After a game over the title menu gains a third entry, continue (`$9F`, `$0116`).

Reset: no button check and no warm-boot signature seen.
