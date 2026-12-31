# Goonies (J) (disk)

Goonies (Japan) (Disk Writer).fds

- MD5: 8391d93059950123959860670580c31b
- SHA1: 1e893f33a7e4bd53afa142612af57d9822930b7e
- SHA256: a4f9a81a9832a875675b0b126a0d1126f71c6e0e1b99e82e3eabe6a4520ddff9

## Secrets

The secrets are the same as in the [cartridge version](goonies-the.md).

### Continue after Game Over

You go on in the same room with new lives. Your score goes back to 0.

1. After you lose the last life, wait for the words GAME OVER.
2. Hold **Up + A** and press **Start**.

**Start** alone does not continue.

Confirmed: tried in the emulator.

### Hidden bonus objects

Invisible spots are spread over the stages. Something appears there only if you touch the spot **while you hold the right buttons**:

| Stage | First time (and 3rd, 5th ...) | Second time (and 4th, 6th ...) |
|---|---|---|
| 1 | **B** | **B + Down** |
| 2 | **Down** | **Down + Left** |
| 3 | **Right** | **Down + Right** |
| 4 | **Up** | **Up + Right** |
| 5 | **B + Down** | **B + Down + Left** |
| 6 | **Left** | **Up + Left** |
| 7 | **B**, and only while you have shots left | the same |
| 8 | **Down** | **Down + Left** |
| 9 | **B** | **B + Right** |

You get a diamond (500 points), a bag (200 points) or a figure that flies across the screen (1000 points).

**The first spot** is in the first room: go to the middle floor, to the far left, below the skull door, and hold **B**. You get the diamond.

In stage 7 you also need the item that lets you shoot with **B**, with at least one shot left.

Confirmed for the first spot: tried in the emulator. The other stages come from reading the game's code. Where the other spots are is not known.

## Technical details

Status: **read in the code; tried in MesenCE.**

Buttons: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Continue

$66D8: on the game-over screen a new press of Start is needed; `and #$88; cmp #$88` on the held buttons `$F7` (Up + A) leads to the continue ($66E7), which clears the score `$07F3`-`$07F5` and sets `$46` = 2 lives.

Seen: with Up + A the game goes on in the same room (`$80`) with `$46` = 2 and a score of 0. With Start alone it does not. For the test the lives and the room were set by hand.

### Hidden objects

$AEE7-$AF48, tables $AF4A (rounds 1, 3 ...) and $AF54 (rounds 2, 4 ...), index = stage `$A3`. The bytes are the same as in the cartridge version ($D082, $D08C). Stage 7 ($AF3D) needs `$05F2` not 0 and B. `$05F2` is set to $32 (50) when an item is taken ($933A), and $9439 uses it when B is pressed.

Seen: with B held on the first spot the score goes up by 500, without B nothing happens. The player was moved there by hand.

### Not a secret

$93E2 tests B together with a state of the player (`$0511`). `$0501` is the player's own copy of the buttons ($7828), not controller 2.
