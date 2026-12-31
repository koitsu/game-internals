# Fantasy Zone II - Opa-Opa no Namida (J)

Fantasy Zone II - Opa-Opa no Namida (Japan).nes

- MD5: 8e20966cdc1d856b0b144c213e22473b
- SHA1: efe943c7835b65daa7a068c0c06f8f2a3cfdbf73
- SHA256: 24c1c9316d28d9f895b9fb97caeeb3a1925ebcc835e2bab3fd7b80830c1d1322

## Secrets

### Continue after the game is over

1. Lose all your ships. Wait until the title is back.
2. On the title press **A, A, A, Up, Up, B, B, B** and then **Start**. You have about five seconds, but a wrong button does no harm.

You start again in the stage where you lost. This works three times; after that the game begins from the first stage. If you lost in the eighth stage, you start in the seventh.

If you press Start without the code, a new game begins and the stage is forgotten.

Confirmed: tried in the emulator with the fifth stage (its number was set by hand). The limit of three and the eighth stage come from reading the code.

## Technical details

Mapper 67, 8x16K PRG, 16x8K CHR. NMI $C8BA, RESET $C096, IRQ $C95B.

Status: **read in the code; the code was tried in MesenCE.**

Buttons: `$065E` held, `$065F` before, `$0A` number of the new button. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- 2:$A6C6, called on the title: the key number in `$0A` (5 = A, 1 = Up, 6 = B) pushes a 1 into `$A8`: three times A, twice Up, three times B, so `$A8` = $FF.
- 2:$92F7: at Start (`$0A` = 7), with `$A9` not 3 and `$A8` = $FF, the stage `$99` is taken from `$AA` and `$A9` goes up. Stage 7 becomes 6. Otherwise $93AF sets `$AA` and `$A9` to 0.
- 2:$9471 saves `$99` in `$AA` when the game is over.

### Test notes

A real game over in the third stage saved `$AA` = 2. With `$AA` = 4 set by hand, the code gave `$A8` = $FF, and Start gave `$99` = 4 and `$A9` = 1. With one press missing the game began in the first stage.
