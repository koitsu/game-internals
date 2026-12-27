# Snake's Revenge (U)

Snake's Revenge (USA).nes

- MD5: e731fa39fbbeac8f33c8bc0487f75021
- SHA1: d6a794630ff545250c46e26d6655f887ae10edee
- SHA256: c054fb5668d7a0867fc2df764bd26734c12584d4620a94c47914bb5c4d40b966

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C093, RESET $FFF2, IRQ $C0F1

Status: **from code, not yet run.**

Pad routine: bank 7 $C1DC. New presses $F5/$F6 (also $30/$31), held $F7/$F8 (also $32/$33).
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

No button sequence was found. The password code (bank 3 $B43B-$B6F0) takes 30 characters and compares a two-byte checksum ($0662/$0663, after $B911). No special word was seen in that part of the code.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $C4F3 | Select, Start | title |
| $C5DE | Select, A | continue menu |
| $DA14 | Start | pause |
| $D4BF | Select | equipment screen |
| bank 4 $9BBF, $A51A, $ACA6 | D-pad, buttons | menus and radio |
| $D8E9 | buttons | transceiver |
| bank 3 $B859 | Start | waits to go on |
