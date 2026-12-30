# Mezase Pachi Pro - Pachio-kun (J)

Mezase Pachi Pro - Pachio-kun (Japan).nes

- MD5: 206313d10ad20a847a6ceaa43979e0ef
- SHA1: fc54e91e9b2c0358d31d942ecc845e9fc6c45d98
- SHA256: 03019cad65f2d2fc8c51702dda245da44d81b0cf0cefe73d3d44ae414ab17463

## Secrets

All codes are entered in the menu of a pachinko machine. Sit down at any machine and press **Select**. The menu has three lines:

- line 1: つづける (continue)
- line 2: やめる (stop)
- line 3: くぎをみる (look at the pins)

You must press exactly as often as the text says.

### Balls without holding A

A 100 coin is stuck in the ball lever, so the balls are shot by themselves.

1. Go to line 3 and press **Select 10 times**.
2. Go to line 1 and press **A**.

Confirmed: tried in the emulator.

### Message and jackpot

1. Go to line 3 and press **Select 12 times**.
2. Go to line 2 and press **Start 7 times**.
3. Go to line 1 and press **A**.
4. You see a message to Kaoru Suzuki, dated 1987.09.20. You also get the stuck coin.
5. While you play, hold exactly **A + Start + Up** for a win.

What the jackpot does depends on the machine: the three reels show 7, 7, 7; or the ball counts as if it had gone into a hole; or a win starts.

Confirmed: the code and the jackpot were tried in the emulator, on one of the three kinds of machine (number 030 in the first parlour).

### Name of the programmer

1. Go to line 3 and press **Select 12 times**.
2. Go to line 2 and press **Start 12 times**.
3. Go to line 1 and press **A**.
4. You see "ぷろぐらむど ばい おのでら たかゆき" (programmed by Takayuki Onodera). You also get the stuck coin.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $F300, RESET $FFD0, IRQ $0700.

Status: **from code; all three menu codes and the jackpot were run in MesenCE on one machine (number 030).**

Pad routine: the controllers are read at bank 7 $F391. `$16` new, `$17` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secrets: codes on the menu of a pachinko machine

Sit down at any machine and press **Select**. A menu with three lines appears: つづける (continue), やめる (stop), くぎをみる (look at the
pins). The game counts Select presses on line 3 and Start presses on line 2 ($D509-$D530), and A then checks the counts ($D2DE).

| On the menu | Effect |
|---|---|
| line 3: Select 10 times; line 1: A | **the ball lever stays on by itself**: a 100 coin is stuck in it, so balls are shot without holding A |
| line 3: Select 12 times; line 2: Start 7 times; line 1: A | a hidden message, the coin, and **the jackpot buttons below begin to work** |
| line 3: Select 12 times; line 2: Start 12 times; line 1: A | a hidden programmer credit, and the coin |

- The counts must be exact. Start resets them, unless the Select count is 10 or 12 ($D7AE).
- The message reads "1987.09.20 すずき かおる ちゃんへ..." (to Kaoru Suzuki), from $D6EF on.
- The credit reads "ぷろぐらむど ばい おのでら たかゆき" (programmed by Takayuki Onodera).
- In the code: the coin is `$065D` = 1 ($CBA2 treats it as A held), the jackpot buttons are `$066C` = 1 ($D316).

#### Jackpot

After the second code, **hold exactly A+Start+Up** (`$98`) while you play. `$0667` must be 0. What happens depends on the kind of machine:

- Bank 2 $8237: the three reels become 7, 7, 7
- Bank 3 $8185: the ball counts as if it had gone into a hole
- Bank 1 $81B6: a win starts, if none is running

Seen in MesenCE, on machine 030 of the first parlour: all three codes work as in the table. With the coin, balls were shot after only turning the
lever with Right; without the code the same buttons shot nothing. After the second code, A+Start+Up made the figure in the middle count and open its
wings, which is a win on this machine. Without the code the same buttons did nothing. The other two kinds of machine were not run.
