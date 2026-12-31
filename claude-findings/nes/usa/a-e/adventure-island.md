# Adventure Island (U)

Adventure Island (USA).nes

- MD5: 8597bf7567619fc688198447d6956459
- SHA1: ac34732d64566947891cd1ece23216db32a06eae
- SHA256: f4083971fb7341ba6560fdd8ef588bd6e2ad450a8694a563cec099a5d306d42e

## Secrets

### Continue after Game Over

You first have to find a hidden egg. After that you can continue as often as you like, until you press Reset or switch off.

**Find the egg:**

1. It is in **Area 1 Round 1**, right before the goal.
2. Jump up at that place and then move away from it. The egg appears.
3. Take what is in it.

**Continue:**

1. On the GAME OVER screen or on the title screen hold any **direction** and press **Start**. On the GAME OVER screen, do not wait too long.
2. You go on in the round you last reached, with 3 lives.

Confirmed: the egg and the continue were tried in the emulator, separately. (The egg was moved near the start of the round for the test.)

## Technical details

Mapper 3 (CNROM), PRG 32K (bank0 $8000, bank1 $C000), CHR 4x8K. NMI $B706, RESET $8000.

Status: **from code; the hidden egg and the continue were run in MesenCE, separately.**

Pad routine $C506: held `$08` (pad 1), `$09` (pad 2, unused).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
$B78B turns Start and Select into new presses in `$0F`.

### Hidden continue: hold a direction and press Start

$B023, reached from both the title ($AE6F) and the game over screen ($B011):

```
lda $08 / and #$0F / and $053D / sta $47
```

- `$47` non-zero skips the code at $8078 that zeroes the area (`$37`) and round (`$38`), so
  the new game starts at the first sub-stage of the **round you last reached**, with 3 lives.
- Any D-pad direction works (`#$0F`). It must be held when Start is pressed.
- `$053D` is 0 at power-on and reset ($8058). It has to be unlocked first.

#### Unlocking it

The only write of a non-zero value is $ACB8 (`$053D` = $FF), run when the player collects
item number 8.

- Item 8 only comes from object type $1A, a hidden egg ($AB04-$AB2C -> type $1C -> $ABB7).
- It appears when the player jumps up into its position and then moves clear of it.
- Decoding all 32 rounds' object lists (`work/advisland/objects.py`) finds **one** type $1A:
  **Area 1 Round 1, x = 7968 of 8192 pixels**, right before the goal.
- $AD33 stops the egg being placed again once `$053D` is set.

The unlock lasts until Reset or power-off, for any number of continues.
On the game over screen the timer `$AB` must not have run out; the title works any time.

Seen in MesenCE: with `$053D` set to $FF by hand, Right + Start goes on in the round I had set (`$37` = 2, `$38` = 1) with 3 lives, from the game over
screen and from the title. With `$053D` = 0 it does not.

For the egg I moved it near the start of round 1-1 in the emulator's memory (from x = 7968 to 320). Jumping through its place and moving clear made it
appear, and collecting it set `$053D` to $FF.

### Related, not button codes

Type $1B is a second hidden egg (item 9, sets `$7B`, which makes a type of moving platform rise):
rounds 1-3, 2-3, 4-3, 5-1 and 7-3. Type $19 hides ordinary items in most rounds.

### Reset

Clears `$053D` and the area. Only $0694 up is kept, which $8949 checks for the high score.

### Other button consumers

Demo exit $80FF, pause $81E3/$81F6, title Start/Select $AE3F/$AE72, play via $B7E8
($84D8-$87D3: walk, jump, throw). No sequence table, no pad 2 use.
