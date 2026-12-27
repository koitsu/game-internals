# 4 Nin Uchi Mahjong (J)

4 Nin Uchi Mahjong (Japan).nes

- MD5: 44f219c48d7b62798d814efacf164865
- SHA1: ea172299af323a27177c897cf340e3544ef3d089
- SHA256: 6a41f126b401cda0fc751981f586f8e67dfa9156a4aa2c5fb79a99e4ca9911d5

4 Nin Uchi Mahjong (Japan) (Rev 1).nes

- MD5: 6d106b111eb177010329f7778468f79d
- SHA1: 15efa139e1ffdb8c35c400dcbb775b86bff80103
- SHA256: 13f795d3a8588175f065649fe9954950c775f1b8e59d8a09619f8978241d0541

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $FD0E, RESET $C000, IRQ $FD77.

Status: **from code, not yet run.**

Pad routine: the controllers are read at $FE96. `$19`; A and B also in `$1A`. Only controller 1 is read.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. This is true for both versions (first release and Rev 1).
$CF61 mixes a read of both controller ports into the random number `$1E`; that is not a button test.

### Reset

No reset trick.
