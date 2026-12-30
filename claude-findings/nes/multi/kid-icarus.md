# Kid Icarus (UE)

Kid Icarus (USA, Europe).nes

- MD5: 9238f69250c73c3f89bda2ba51831f45
- SHA1: b11b8c90b25ae6818427b494f24f79a9a112f2ee
- SHA256: 931786d6920dea7f9e183d907d3c4cff123197fcd14ae4066f1e817df32fd02f

Kid Icarus (USA, Europe) (Rev 1).nes

- MD5: 77982c27f0589225d94f2b48b11915e3
- SHA1: 80403d335eee9636959b9ae2efa3e27014c7a779
- SHA256: 335d09f48e5ebb1d7123d1599c5867b9e52b5b4393b7ad92c39cf6a064424233

## Secrets

### Haggle in a shop

The shopkeeper changes his prices, once per visit. They go down if you are strong enough for the world you are in, and up if you are not.

1. Go into the shop whose keeper says "MAY I HELP YOU?". In the other kind of shop ("TRY BUYING FROM ME") it does not seem to work.
2. Hold **A + B** on controller 2.

| World | Prices go down with | Prices go up with |
|---|---|---|
| 1 | Strength 2 or more | Strength 1 |
| 2 | Strength 3 or more | Strength 1 or 2 |
| 3 | Strength 4 or more | Strength 1, 2 or 3 |

The Strength you begin the game with is 1.

It is the same in both versions of the game.

Confirmed: the haggling was tried by the user. That the other shop does not react comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, CHR RAM. NMI $C866, RESET $FF80.

Status: **from code; the haggling was confirmed by the user.**

Pad routine: $EB39. `$F6`/`$F7` new, `$F8`/`$F9` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: haggle in a shop

In a shop, hold **A + B on controller 2** (bank 6 $8C5E). The shopkeeper changes his prices, once per visit. They go **down if Pit's Strength is higher
than the first number of the stage**, otherwise **up**.

| World | Prices go down | Prices go up |
|---|---|---|
| 1 | Strength 2 or more | Strength 1 |
| 2 | Strength 3 or more | Strength 1 and 2 |
| 3 | Strength 4 or more | Strength 1 to 3 |

Here the Strength you begin with counts as 1. The game stores it as 0 in `$0152`, and the world in `$012F`; the rule is the table at $EFBA. The
three prices of each item (normal, lower, higher) are in the table at $EFA2.

The check is in the routine of the shop that greets you with "MAY I HELP YOU?" ($8C33). The other shop, whose keeper says "TRY BUYING FROM ME" and
gives credit, has its own routine ($9067), and that one does not look at controller 2. That is from the code only.

### Passwords

24 letters give 18 bytes; the last is the checksum of the other 17 ($ABC6 to $AC4C). There are no special words.

### Other checks

The pad routine also stores bit 2 of $4016 (the Famicom microphone) in `$73`, but nothing in this version uses it.

### Reset

No button check and no Reset counter.

### Version: PRG1

Same result: all 56 uses of the button variables are the same, except that some routines lie elsewhere. I did not compare the passwords byte by byte.
