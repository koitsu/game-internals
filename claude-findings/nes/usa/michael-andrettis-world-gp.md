# Michael Andretti's World GP (U)

Michael Andretti's World GP (USA).nes

- MD5: 57c9d03c1456d2fe3cc59cbc832e22fe
- SHA1: 86d5f07060311a153913dab562d24833895d61c7
- SHA256: 9fd2fe156daa514a233eb9c06be0e60d2cec9d4ec9b379532fd125e99cec73f2

## Secrets

### Start in any championship round

1. Choose **GRAND PRIX MODE**, then **CONTINUE**.
2. As the password enter **SAMMY**, leave one place empty, then one letter for the level and one letter for the round:

| Level | Letter | Rounds | Letters for the round |
|---|---|---|---|
| 1 | **A** | 4 | **A**-**D** |
| 2 | **B** | 5 | **A**-**E** |
| 3 | **C** | 6 | **A**-**F** |
| 4 | **D** | 7 | **A**-**G** |
| 5 | **E** | 8 | **A**-**H** |
| 6 | **F** | 10 | **A**-**J** |
| 7 | **G** | 12 | **A**-**L** |
| 8 | **H** | 14 | **A**-**N** |
| 9 | **I** | 16 | **A**-**P** |

3. Leave the rest empty and choose **END**.

The championship goes on at that level and round.

Confirmed: tried in the emulator. Tried with level 9, round 4. The letters were written into the memory by hand; the last step was done with the buttons.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB12, RESET $F9C6, IRQ $01FD.

Status: **read in the code; tried in MesenCE.**

Buttons: `$0300` held, `$0302` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 6 $99E4 calls $9AAD before the normal password check. It compares the password `$05F9`... with 12 00 0C 0C 18 46 at $9AF0 (A = 0, B = 1, ..., 46 = empty).
- $9AD8 then takes the next two letters: the first must be below 9 and goes to `$05D5` (level), the second must be below the number of rounds at $A131 (4 5 6 7 8 10 12 14 16) and goes to `$05D4`.
- Sammy is the company that published the game.

### Seen in MesenCE

SAMMY, empty, I, D: the ranking showed LEVEL 9 ROUND 04.
