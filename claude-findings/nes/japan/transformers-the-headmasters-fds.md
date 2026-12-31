# Transformers - The Headmasters (J) (disk)

Transformers - The Headmasters (Japan).fds

- MD5: 2c825a7ea11d9b95633f78f7e1535394
- SHA1: 07dd1970c022a1642c892f26ec1be5a2cc05c617
- SHA256: d67b1e9c2ca5b87ecc593db18b154e724d747f8c9b325d97f249cf2b02a55c79

## Secrets

### A name with better values

Enter **N.GOTOH** as the name on the screen NAME ENTRY. The game then gives the five characters of that player other start values.

What the values mean is not known. Not tried yet: this comes from reading the game's code. N. Gotoh is probably somebody who made the game.

## Technical details

Status: **read in the code.** Nothing was run. In MesenCE the name screen was reached, but no letters could be entered.

Buttons: `$C7` held, `$C8` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 32 $D77D compares the eight letters of the name (`$0700` + place) with 18 26 11 19 1E 19 12 0A at $D79E (space = 0A, A = 0B, ...). If they are the same, it copies the next 20 bytes (five times 01 10 04 04) behind the name.
- A normal new name gets the 20 bytes at $DC06 ($D886).
