# Ikari III - The Rescue (U)

Ikari III - The Rescue (USA).nes

- MD5: 3240b6f579445bf90f57968ece120822
- SHA1: 7ee312dfdb9bb2d205b263e145e13cd4f9e35594
- SHA256: 8e189a3d8f587dcdf6d3ad596e78b59fbae9edbc6b46b5a45769e2da13e64d6c

## Secrets

### Join in, or come back after your last life

1. Hold exactly **A + Up + Right** on the controller of the player who is out.
2. The player comes back with 3 lives and a score of 0.

It works any number of times while the other player is alive. It also lets player 2 join a game for one player.

Confirmed: tried in the emulator. (For coming back, player 1 was put out of the game by hand.)

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C048, RESET $C000.

Status: **from code; joining a one-player game and coming back after the last life were run in MesenCE.**

Pad routine: $C101. `$2D`/`$2E` held, `$31`/`$32` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: come back after your last life

**When a player is out of the game, hold exactly A + Up + Right on that player's controller.**

$CC54 checks this for a player whose `$0400,x` has bit 7 set, but not in the demo. That player gets 3 lives (`$043A,x`),
their score is cleared, and they are put back into play ($D92D). It also sets `$7F` to two players.

- It works any number of times, as long as the other player is still alive.
- Because it only asks whether the player is out, it also lets player 2 join a one-player game.

Seen in MesenCE: A + Up + Right on controller 2 brings the second player into a one-player game, with 3 lives.
With two players, player 1 was put out by hand (`$043A` = 0, `$0400` = $80). With A + Up + Right he comes back with 3 lives; without it he stays away.

### Other checks

| Where | What it does |
|---|---|
| $C36F | Title: Select chooses, Start begins |
| $C44D | Start pauses |
| $C45F | Select opens another screen |

### Reset

No signature, no button check, no Reset counter.

### The Japanese version

[Ikari III](../../japan/f-j/ikari-iii.md) has the same code and the same button tests. Only the choice after a lost game differs: it lets you continue three times, then only a new game is left. This comes from the code only.
