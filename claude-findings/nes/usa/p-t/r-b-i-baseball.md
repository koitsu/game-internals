# R.B.I. Baseball (Tengen and U)

R.B.I. Baseball (USA) (Unl).nes

- MD5: e5c6c0e07ff996c5dd8c4c9249347fee
- SHA1: c2968e1a7a4cce7b3e07da87f4854057f402e904
- SHA256: 8b793a5dcd56e9dd1f0219b228b6df29b8878df739215851e818d73e8cb3b339

R.B.I. Baseball (USA).nes

- MD5: 2962b32dd38af87a08bdb6d5eba88158
- SHA1: 2d0dda5ed8b10ddbdff416592d331b4a8498d065
- SHA256: 233d55cc8dfc3405e3702994f55e09f84f0c2f1c7b424ad6f4a75ba9130e6695

## Secrets

No secret button code that works was found in either version (Tengen and Nintendo licence).

A tool of the developers on controller 2 is still in the game, but it is switched off. It worked in the emulator only after the game's memory was changed.

## Technical details

Mapper 206, 4x16K PRG, 4x8K CHR. NMI $F05B, RESET $F000, IRQ $F000.

Status: **from code; the memory viewer of the (U) version was run in MesenCE.**

Pad routine: bank 3 $F1FE. Held $09/$0A (controller 1/2), new presses $0B/$0C.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Two variations were read. They hold the same game, and everything below is true for both, at the same addresses.

### Variation: Tengen

Tengen's own release. The line of text at bank 0 $AF58 is blank.

### Variation: (U)

The same line says "LICENSED BY NINTENDO OF AMERICA INC." These 31 bytes are the only difference between the two.

### Result: no working secret codes

### Leftover: a memory viewer on controller 2 (switched off)

The programmers' own debugging tool is still in the ROM. It needs controller 2:

- **Hold Down, press B** ($ECA5): freezes and unfreezes the game ($0110).
- **Hold Down, press A** ($ECC0): turns the memory editor on and off ($0111). It shows an address and the byte stored there as sprites. Down and Up move between the digits, Left and Right change them, and A writes the byte.

It does not work in either ROM. The main loop still calls both parts, but one byte too early, where an `rts` was put in:

```
F04F jsr $ECBF     ; ECBF is rts, the tool starts at ECC0
F052 jsr $ECA4     ; ECA4 is rts, the freeze starts at ECA5
```

Nothing else calls $ECA5 or $ECC0. Changing the two bytes at $ECBF and $ECA4 to `nop` brings the tool back.

Seen in MesenCE with those two bytes changed in the emulator's memory: six digits stand at the right edge of the screen. The upper four are the address
(`$11`, `$10`), the lower two the value (`$13`). `$12` is the chosen digit, 0 to 5. Right raises it. Down+B switches the freeze flag `$0110`.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $F511, $F53E, $F5A3, $F5D1 | Select, Start | Title, demo |
| $F6A4, $F6C7 | Select, Start | Choice of game type |
| Bank 2 $A0E4 | A, Left, Right | Team choice |
| Bank 2 $AA28 | Start | Pause |

### Reset

$F000 starts over. No warm-boot check.
