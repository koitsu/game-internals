# Wagyan Land (J)

Wagyan Land (Japan).nes

- MD5: 6e4a2754a59f9c6ca2f2ba6c5a8a2233
- SHA1: 7c4a68212dc7d36dae8d351c916ffc6f2840b8b5
- SHA256: 07c321274afbcf72b14b2ce4eb50fe32a72ec3654f12e869bad99d39cd4c5d0d

## Secrets

All three codes are for the title screen (PUSH START). One wrong button blocks that code until the title comes again.

### Other stages

1. On the title press **Down, Down, A, Down, Down, Down, B, Down**. A sound plays.
2. Start the game. The stages look the same at first, but there are more enemies.

Confirmed: tried in the emulator. Only the beginning of stage 1 was compared.

### Practice the boss games

1. On the title press **Up, Up, A, Up, Up, Up, B, Up**.
2. A message welcomes you to a secret screen. Choose a combination and press **Start**.

You can play the word chain game (shiritori) and the memory game against the bosses.

Confirmed: tried in the emulator.

### The cave scene

1. On the title press **Up, Down, Right, Right, A, B, Left, Left, Down, Up, B, A**.

Wagyan walks in a cave while the enemies and objects of the game fly across the screen.

Confirmed: tried in the emulator.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $FCF7, RESET $FC99, IRQ $FE31.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FF34. new `$65`, held `$66`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All three codes are for the title screen. One wrong button blocks that code until the title comes again.

### Secret 1: other stages

**Down, Down, A, Down, Down, Down, B, Down** ($C5AA, table $C663). A sound plays and `$0706` = 1. The game then reads other addresses from its stage list (bank 3 $856A), so this is a **second set of stages**.

Seen in MesenCE (26 December 2026): enter all three on the title screen (PUSH START). Secret 1 sets `$0706` = 1; the other stages were not looked at.

### Secret 2: a hidden screen

**Up, Up, A, Up, Up, Up, B, Up** ($C5F9, table $C65B). The game goes to its mode 7 ($C41E), a screen of its own. I could not tell from the code what it offers.

Seen in MesenCE (26 December 2026): a message appears: "ここへ くるとは おまえ なかなか やりおるな！ ここだけの はなしだが これは ひみつのがめんだ しりとりと しんけいすいじゃくが たのしめるぞ！" (You are quite good to have come here! Just between us, this is a secret screen. You can enjoy the word chain game and the memory game!) Below it you choose a combination, and Start begins a word chain game against a boss. So it is a **practice mode for the two boss games**.

### Secret 3: another hidden mode

**Up, Down, Right, Right, A, B, Left, Left, Down, Up, B, A** ($C622, table $C64F). The game goes to its mode 13. What it shows is not known from code only.

Seen in MesenCE (26 December 2026): Wagyan walks in a cave while the enemies and objects of the game fly across the screen. No text appeared in about 45 seconds. It looks like the scene of the ending (a guess).

### Read again

- `$0706` = 1: bank 3 $856A takes the second pair of pointers from each entry of the stage list for all the stage data, and bank 0 $ACEB and $AD99 (objects) and bank 3 $86D2 and $9921 change as well.
- Mode 13 (`$71` = $0D) is set directly only at $C648, by this code. It goes through $C135 to a routine of its own with about 20 steps (8K bank 6, $B263, steps in `$72`). So it is not simply the normal ending mode; what it is for is still a guess.

To test: `$0706` = 1, then start and compare stage 1 with the normal one.

Seen in MesenCE (26 December 2026): with the code (`$0706` = 1) the title turns blue and a second Start is needed. In stage 1 two flying enemies came towards the hero at the first hill; without the code there was nobody at that place.
