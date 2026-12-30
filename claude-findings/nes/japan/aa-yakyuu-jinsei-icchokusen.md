# Aa Yakyuu Jinsei Icchokusen (J)

Aa Yakyuu Jinsei Icchokusen (Japan).nes

- MD5: 038fcce6f4363f69515657c731ab2761
- SHA1: 90ef6ee91e8f8bf11046faee3e80fe88f276d8d7
- SHA256: 6584a20186b995ca08b73c31783d60bce4eb01bd56d1b67a4498c8a30e51b651

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

### See the next demo scene

This is only a small oddity of how the game starts, not a real secret.

1. Leave the title alone until the demo runs.
2. Press **Reset** while the demo is running. The game goes on to the next of its seven demo scenes. After the seventh it begins with the first again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C106, RESET $FFB0, IRQ $C103.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 31 $DFD5. buttons `$98`/`$99`; the direction as a number in `$96`/`$97` ($BD0E).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. A, B, Start and Select are each tested on their own ($BCA8-$BCD7), directions as one of eight numbers.
Start on some scenes jumps to $FFB0, which restarts the program and brings the title back.

The computer players use the same variables: $F080 writes random directions and random A or B presses into `$96` and `$98`.

### Reset

The program starts over from the title. No signature in RAM was found.

### Reset during the demo

If you press **Reset while the demo is running** (`$0750` set), the game goes on to the next of its seven demo scenes: bank 31 $C214 raises `$0753`, and after the seventh it starts with the first again. This is a small thing of the start-up code, not a secret.

Seen in MesenCE (26 December 2026): each Reset during the demo gave another scene.
