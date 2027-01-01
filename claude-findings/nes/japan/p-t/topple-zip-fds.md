# Topple Zip (J) (disk)

Topple Zip (Japan).fds

- MD5: c8624f3bcf49d77b55af05baab88c074
- SHA1: 0d02020d3250a252f26e963f23674df39be8bdb8
- SHA256: d03ec3ec1701ecd9fb31d4a61c087f00818c4409a93ac32e37072220bc427670

## Secrets

### Names that protect you

1. In the menu move with **Select** to ナマエ トウロク, press **A**, and choose an empty place.
2. Type one of these names: **セカイヘイ**, **ロマンテク**, **PIXEL**, **アトミツク**. End with オワリ.
3. Turn the disk when the game asks for it, and play.

With such a name you do not lose energy, and your number at the bottom does not go down when you are hit. But you also cannot win energy back.

It works only right after you typed the name. If you switch off and go on later with コンティニュー, the name is an ordinary one.

Confirmed: tried in the emulator with セカイヘイ. The other three names come from reading the code.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

Pad routine: the controllers are read at file 11 $6AA2. Buttons in `$3E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 12 $945C, after the name was typed ($955A): the five letters are compared with the four words at $94AC (ア = 80, no ヲ; A = CA). If one is the same, `$DA` = 1, else 0.
- $8B6E: with `$DA` set the five digits at `$80` are not lowered. $8CDA and $8CF9: `$7D` (energy) is not lowered, by hits or by time. $8CBC: `$7D` is not raised.

Seen in MesenCE (31 December 2026): セカイヘイ typed with the buttons gave `$DA` = 1, also after the disk was turned. In the next 2700 frames $8CF9 ran but never $8CFD, `$7F` stayed the same and the number at the bottom stayed at 100. The name セカイヘウ gave `$DA` = 0; `$7F` went down from FE to F3 and the number from 100 to 90. After a restart コンティニュー with the saved セカイヘイ gave `$DA` = 0: only $955A calls $945C.
