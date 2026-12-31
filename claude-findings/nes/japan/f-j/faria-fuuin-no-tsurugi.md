# Faria - Fuuin no Tsurugi (J)

Faria - Fuuin no Tsurugi (Japan).nes

- MD5: 428e7c83f126c449ad19410272aa74ef
- SHA1: 5812a436b142528f8ece66adb42c32ed9eacd0d8
- SHA256: aebd819fdcac309f3bc220fd8973a422d6ebc4af23baa921b1a7cb44fe64ff99

## Secrets

Choose the second line of the menu (ぼうけんをはじめる), take a free place, and type one of these names.

### むしか: picture and music

Type **む, し, か** and then choose **おわる**. The picture from the end of the game appears. **A** plays the next piece of music, **B** the one before.

Confirmed: the picture was seen in the emulator. The music buttons come from reading the code.

### つっょい: a very strong hero

Type **つ, small っ, small ょ, い**. You begin at level 29, with 250 life points, attack and defence at 100, and 99999 gold.

Confirmed: tried in the emulator. The values were read from the memory of the game.

### っりわお: everything already done

Type **small っ, り, わ, お** (it is おわりっ, "the end", backwards). You begin with every event of the story marked as done.

Confirmed: the name works in the emulator (all the marks were set). What the game is like after that was not tried.

The [American version](../../usa/f-j/faria-a-world-of-mystery-danger.md) has the last two with other names. The picture is missing there.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CF36, RESET $FFD0, IRQ $FFD0.

Status: **read in the code; all three names were tried in MesenCE.**

Buttons: `$F7`, `$2E`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

The name is typed into `$6E00`. After it, bank 1 calls three checks:

- $AD4C calls $BC85: compares with $BC9B (F1 DC D6 C0 = むしか and an empty place) and runs routine $54, 6:$A744 (picture and music).
- $AD55 calls $BC3B: compares with $BC68 (E2 CF CE D2 = つっょい), copies 25 bytes from $BC6C to `$6910`, and the gold to `$6960`-`$6962`.
- $AD58 calls $BC1C: compares with $BC37 (CF F8 FC D5 = っりわお) and sets `$6959`-`$695D` to $FF.

The picture routine is also in the American version (6:$A706), but nothing calls it.

### Test notes

All three were typed on the letter board: the picture appeared; `$6910` = $64 and `$6912` = $FA; `$6959` and `$695D` = $FF.
