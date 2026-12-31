# Tenchi o Kurau (J)

Tenchi o Kurau (Japan) (Rev 1).nes

- MD5: 9a555abc2a68c1e3bdcbf2493d5e4341
- SHA1: a2da4abdd24344a23901eff294cacd054bc791fe
- SHA256: 40f19e179b84a4a2576d678dd97d9d1dc0925ea848841e6b030ffecfa73a8367

Tenchi o Kurau (Japan).nes

- MD5: 836b172d1bb2ee6fad82affd17865ca8
- SHA1: edfc348a244a94c99853b7578ccdd06bf4de2d9a
- SHA256: 5ef6a6dc083a604fc9d44c18c1936591496d49a6e6e172f9829d9e7669115912

## Secrets

### The counterspell against Si Ma Yi's thunder

This is a riddle of the story, not a cheat. It works as in the American version, [Destiny of an Emperor](../../usa/a-e/destiny-of-an-emperor.md).

1. In the battle with Si Ma Yi (司馬懿, Shiba I), wait until he calls down his thunder.
2. Within about 4 seconds press **Up, Up, Down, Down, Left, Right, Up, Down**. After a wrong button start again.
3. The thunder fails and the battle goes on. If you do not finish in time, the thunder defeats you.

It is the same in both Japanese versions of the game.

Not run in the Japanese game. Its code for this is the same as in the American version, where it was confirmed by the user.

### Other secrets

No other secret button code was found in the parts of the code that check the buttons.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $EE79, RESET $FFD8, IRQ $EE79.

Status: **from code. The counterspell was confirmed by the user in the American version, which has the same code.**

Pad routine: the controllers are read at bank 15 $C28B. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The counterspell against the thunder

Bank 14 $B2E7-$B31B, table $B31C (first version: 4 bytes earlier, $B2E3 and $B318): `08 08 04 04 02 01 08 04`. It runs for enemy officer `$75` = $4E ($AF61). `$F2` gives 256 frames, about 4 seconds; a wrong button starts the sequence again. Success shows message $2D2.
The three programs (this one, the first Japanese version and the American one at $B289, table $B2BE) were compared: the instructions, the buttons, the time, the officer and the message numbers are the same. The name Si Ma Yi comes from the American version.
It is a riddle of the story, not a cheat, and the same as in the American version, [Destiny of an Emperor](../../usa/a-e/destiny-of-an-emperor.md).

### Result: no secret button codes

There is no other table of buttons. The versions do not differ here.
