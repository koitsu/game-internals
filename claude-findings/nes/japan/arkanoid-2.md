# Arkanoid 2 (J)

Arkanoid II (Japan) (En).nes

- MD5: 505158927d6a4a03ec103ee08cfdebcf
- SHA1: e352ddd87d911fea5f637c907aab744e11bb7142
- SHA256: 1db1d607aacbc998e51939dcbe510d141bd7b64f6e5116f6ec964c5544f4fb92

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 152, 4x16K PRG, 16x8K CHR. NMI $C1BA, RESET $C154, IRQ $C1E4.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 3 $D68C. `$37`/`$38` new, `$35`/`$36` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

Bank 3 $D6A6 also reads the Vaus paddle.
