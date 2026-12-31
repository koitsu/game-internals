# Wanpaku Duck Yume Bouken (J)

Wanpaku Duck Yume Bouken (Japan).nes

- MD5: ea60db5f44e413a04d9603ca97a7a0fd
- SHA1: 70ab85afca0d2a1e302c13ecc02928a33500dc14
- SHA256: b4c13a81711a35416a9d2dd71194a627e73816cad8bf07f7ad9cbcdb7a984502

## Secrets

### Come back in from the top when you fall

This is probably a leftover of the developers.

1. Fall through a hole that leads to the room below.
2. While you fall, hold **Up** on controller 2.
3. Scrooge drops out at the bottom of the screen and comes back in at the top of the same room.

It probably does not save you from deadly pits.

Confirmed: tried in the emulator, in the first area of the Amazon. The [American version](../../usa/a-e/duck-tales.md) does the same.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $FEE0, IRQ $C000.

Status: **read in the code; tried in MesenCE.**

Pad routine: bank 7 $C1C3. Buttons: `$14`/`$15` new, `$16`/`$17` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $E611-$E625: while Scrooge falls (`$0780` bit 2), Up on controller 2 (`$17` & 08) returns before the move to the room below. No flag guards it, and it is the only place that reads controller 2. In the American version it is at $E704.
- Seen at the hole in the first area of the Amazon: without Up, Scrooge falls into the room below (`$F1` goes from 5 to 6). With Up on controller 2, `$F1` stays 5, his height `$0640` runs over from the bottom to the top, and he lands in the same room. For the test he was moved above the hole by hand.
- Bank 7 $E594 and $E931: B + Down while jumping, the normal pogo jump.
