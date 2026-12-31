# Destiny of an Emperor (U)

Destiny of an Emperor (USA).nes

- MD5: 524749dd52237cbf30fd75257b84c6e7
- SHA1: cc58ba9c622b0ee09ccef2ed9f9e2deef4b518d4
- SHA256: 82bd336d183b7f1e19a39303dd9c4da14a62d19abe5530e2719004926cb464e4

## Secrets

### The counterspell against Si Ma Yi's thunder

This is a riddle of the story, not a cheat. The game tells you the answer itself.

1. In the battle with Si Ma Yi, wait until he calls down his thunder.
2. Within about 4 seconds press **Up, Up, Down, Down, Left, Right, Up, Down**.
3. He says "My thunder failed?! Then brute force will suffice", and the battle goes on. If you fail, the thunder defeats you.

After a wrong button start again.

Confirmed by the user.

No other secret code was found.

## Technical details

Mapper 1 (MMC1), PRG 16x16K, CHR RAM. NMI/IRQ `$EE79`, RESET `$FFD8` -> `$EFC9`.

Status: **from code; the counterspell was confirmed by the user.**

Pad routine `$C280` (controller 1 only): new `$F5`, held `$F7`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The counterspell against Si Ma Yi's thunder

When Si Ma Yi calls down his thunder, press **Up, Up, Down, Down, Left, Right, Up, Down**.

- Bank 14 `$B289`-`$B2BE`, table `$B2BE`: `08 08 04 04 02 01 08 04`. It runs for enemy officer `$75` = `$4E`
  (`$AF01`).
- Only new presses count. A wrong button starts the sequence again.
- The whole sequence must be finished within 256 frames, about 4 seconds (`$F2`).
- Success: message `$2D2`, "My thunder failed?! Then brute force will suffice", and the battle goes on.
- Failure: the screen flashes and the thunder defeats you (`$B20C`).

**The game tells you this itself.** Message `$2CF`, decoded from the ROM's compressed text, gives the same eight
directions and says to enter them while he is calling the thunder. It is an in-story puzzle, not a cheat.

### Result: no hidden cheat codes found

### Other checks

| Where | What |
|---|---|
| `$F2A8`-`$F2DF` | At one map position, with item `$15`, pressing Up 6 times uses the item and advances `$6579` (story event) |
| `$886C` | Start skips the title and intro |
| `$92B2` | Holding Start skips scrolling text |
| `$F152` | A and Select in the field, normal play |
| Other menus | normal |

### Reset

Nothing special.
