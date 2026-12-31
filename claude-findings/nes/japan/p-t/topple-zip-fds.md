# Topple Zip (J) (disk)

Topple Zip (Japan).fds

- MD5: c8624f3bcf49d77b55af05baab88c074
- SHA1: 0d02020d3250a252f26e963f23674df39be8bdb8
- SHA256: d03ec3ec1701ecd9fb31d4a61c087f00818c4409a93ac32e37072220bc427670

## Secrets

### Names that protect you

Choose ナマエ トウロク and type one of these names: **セカイヘイ**, **ロマンテク**, **PIXEL**, **アトミツク**.

With such a name you do not lose energy and your number at the bottom does not go down when you are hit.

But you also cannot win energy back.

Not tried yet: this comes from reading the game's code. The tries in the emulator did not switch it on, because the name was written into the memory in the wrong way or at the wrong time.

## Technical details

Status: **read in the code.** MesenCE was run, but the test did not work.

Pad routine: the controllers are read at file 11 $6AA2. Buttons in `$3E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 12 $945C, after the name was typed ($955A): the five letters are compared with the four words at $94AC (ア = 80, no ヲ; A = CA). If one is the same, `$DA` = 1, else 0.
- $8B6E: with `$DA` set the five digits at `$80` are not lowered. $8CDA and $8CF9: `$7D` (energy) is not lowered, by hits or by time. $8CBC: `$7D` is not raised.
