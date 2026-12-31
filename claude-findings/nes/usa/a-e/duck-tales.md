# Duck Tales (U)

DuckTales (USA).nes

- MD5: 2672343a1f33a2766050f8dfd405906f
- SHA1: e2004d265e44e851f3c6053314af62a05fc4a595
- SHA256: 23f395b26644e9fce38b02973f16d8de2a69c358fd7934ec63404acafa1cfeb3

## Secrets

### Come back in from the top when you fall

This is probably a leftover of the developers.

1. Fall through a hole that leads to the room below.
2. While you fall, hold **Up** on controller 2.
3. Scrooge drops out at the bottom of the screen and comes back in at the top of the same room.

It probably does not save you from deadly pits.

Confirmed: tried in the emulator, in the first area of the Amazon.

No button codes and no passwords were found.

## Technical details

Mapper 2 (UxROM), PRG 8x16K, CHR RAM. NMI/IRQ `$C000`, RESET `$FEE0`.

Status: **from code; the controller 2 leftover was run in MesenCE.**

Pad routine `$C1AB`: new `$14` (pad 1) / `$15` (pad 2), held `$16` / `$17`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Leftover: hold Up on controller 2 while falling

**What it does: Scrooge does not fall into the room below. He drops out at the bottom of the screen and comes back in from the top of the same room.**

Bank 7 `$E704`-`$E718`, in normal play with no flag guarding it:

- While Scrooge is falling (`$0780` bit 2), the game waits until his height `$0640` reaches `$E0`, the bottom of the
  screen. It then moves to the room below (`$E719`-`$E73A`).
- **If Up is held on controller 2, the routine returns first, so that move does not happen.**

The [Japanese version](../../japan/u-z/wanpaku-duck-yume-bouken.md) has the same code. This is the only place in the game that reads controller 2. It looks like a developer leftover.

He comes back at the top because `$0640` is a one-byte height, and the code
that adds the falling speed (`$F27A`) lets it run over from $FF to 0. It is not proven to save him from pits: that death is a separate check (`$D1BF`-`$D1CC`) which
does not look at controller 2.

Seen in MesenCE, in the first area of the Amazon, inside the stone building with the vine that leads underground:

- Without Up, Scrooge falls through the hole and lands in the cave below (room `$F1` goes from 5 to 6).
- With Up held on controller 2, he falls out at the bottom, comes in again at the top of the screen and lands on the roof of the building. The room stays 5.

For the test I moved him into the building by hand (`$0720`, `$0730`, `$0640`) and let him fall from there. In normal play he climbs down the vine;
climbing uses other code (`$E806`), which does not look at controller 2.

### Result: no button codes or passwords found

### Other checks

| Where | What |
|---|---|
| `$D5A9` | Difficulty menu: Select or Left/Right, then Start |
| `$D72C` | Stage select, normal |
| `$DB46` | Start pauses |
| `$E3C4` | Select, normal play |
| `$EE05`, `$EE24` | A/B answers in conversations |

### Reset

`$FEE0` clears all RAM, so a Reset cannot be told apart from a power-on. There is no Reset trick.
