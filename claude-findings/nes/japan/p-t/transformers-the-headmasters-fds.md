# Transformers - The Headmasters (J) (disk)

Transformers - The Headmasters (Japan).fds

- MD5: 2c825a7ea11d9b95633f78f7e1535394
- SHA1: 07dd1970c022a1642c892f26ec1be5a2cc05c617
- SHA256: d67b1e9c2ca5b87ecc593db18b154e724d747f8c9b325d97f249cf2b02a55c79

## Secrets

### All five robots at full strength

1. Choose NAME ENTRY with **Start**. Move with **Select** to an empty place and press **Start**.
2. Type **N.GOTOH**: choose the letters with the D-pad and press **A**. The last place stays empty.
3. Go to ENTRY END with **Select** and press **Start**.
4. Choose this name with **Select** and press **Start**.

You begin with all five robots, and all their bars are full. With another name you begin with one robot, and only one of its three bars is full.

Confirmed: tried in the emulator. N. Gotoh is probably somebody who made the game.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$C7` held, `$C8` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 32 $D77D compares the eight letters of the name (`$0700` + place) with 18 26 11 19 1E 19 12 0A at $D79E (space = 0A, A = 0B, ...). If they are the same, it copies the next 20 bytes (five times 01 10 04 04) behind the name.
- The copy is made when the name is chosen, so the list of names still shows one robot.
- The four bytes are: 1 = there, $FF = not there; energy, at most $10; two more values, at most 4. In play they are at `$67` to `$7A`.
- A normal new name gets the 20 bytes at $DC06 ($D886).

Seen in MesenCE (31 December 2026): with N.GOTOH `$67`-`$6E` = 01 10 04 04 01 10 04 04 and five robots with full bars on PLAYER SELECT; with the name N 01 10 00 00 FF 00 00 00 and one robot.
