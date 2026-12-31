# Adventures of Lolo (U)

Adventures of Lolo (USA).nes

- MD5: c0b0b485d2646c13ef9032d83e725f3e
- SHA1: 576aba834b6d9f47c3656651d19c10ba36504278
- SHA256: 144f0048313340500d65b2ff3f5a65088fbb27399116e1ec9523849f6a60c5bd

## Secrets

No secret code was found: no hidden button sequences and no special passwords. But there is a password for every room.

### Passwords for all 50 rooms

| Floor | Room 1 | Room 2 | Room 3 | Room 4 | Room 5 |
|---|---|---|---|---|---|
| 1 | BBBV | BCBT | BDBR | BGBQ | BHBP |
| 2 | BJBM | BKBL | BLBK | BMBJ | BPBH |
| 3 | BQBG | BRBD | BTBC | BVBB | BYZZ |
| 4 | BZZY | CBZV | CCZT | CDZR | CGZQ |
| 5 | CHZP | CJZM | CKZL | CLZK | CMZJ |
| 6 | CPZH | CQZG | CRZD | CTZC | CVZB |
| 7 | CYYZ | CZYY | DBYV | DCYT | DDYR |
| 8 | DGYQ | DHYP | DJYM | DKYL | DLYK |
| 9 | DMYJ | DPYH | DQYG | DRYD | DTYC |
| 10 | DVYB | DYVZ | DZVY | GBVV | GCVT |

Confirmed: tried in the emulator.

### Good to know

During play **Select** gives up a life and starts the room again.

Confirmed: tried in the emulator.

## Technical details

Mapper 1 (MMC1), PRG 2x16K. NMI $DC88, RESET $C000.

Status: **from code; all 50 room passwords were run in MesenCE.**

Pad routine $DC50: held `$08` / `$09`, new `$0A` / `$0B` (pad 1 / pad 2). Pad 2 is never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

**No secret codes.** There are no button sequences, no special passwords and no Reset trick.

### Every input check

| Where | Code | Does |
|---|---|---|
| Intro | $DCB2 | Start skips it |
| Title | $916A | Up/Down/Select move the cursor, Start chooses |
| Password screen | $951E-$9657 | normal letter entry |
| Game over | $939D | Start returns to the title |
| In play | $AC29 | **Select gives up a life and restarts the room** |
| In play | $AC5A, $B2B7 | movement; A shoots or uses a power |

Reset clears all RAM ($C02A-$C043), so nothing carries over.

### Passwords

$965A-$9685: the first two letters are the room number, the last two are a check value
(`~room + $0E`). Rooms $00-$31 (50 rooms) are accepted; everything else is rejected.
There is no comparison with fixed words.
Letters stand for 0-15 in this order: `BCDGHJKLMPQRTVYZ`.

Computed from that rule. Seen in MesenCE: all 50 are accepted and set the right room (`$55`); GDVR, which would be a 51st room, is refused.
Five rooms per floor:

Seen in MesenCE (26 December 2026): Select takes a life (5 to 4) and the room starts again.
