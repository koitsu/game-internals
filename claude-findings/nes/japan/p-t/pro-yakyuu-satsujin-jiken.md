# Pro Yakyuu Satsujin Jiken! (J)

Pro Yakyuu Satsujin Jiken! (Japan).nes

- MD5: 93f3f4d7f704778af1895dc7c2d7f251
- SHA1: bb85cd8325557f2d00149bb89d9aa1e9b1fc339a
- SHA256: d941c3d4cde0c33d208a719493ed84c15dbe9f5b793de0bd8cbcb176073e5f7d

## Secrets

### Telephone numbers

At a telephone you can dial any number, and the game knows seven of them. If they work before the story has told you a number was not checked.

- 045-177-0779
- 03-117-2698
- 03-117-8496
- 044-104-8814
- 045-177-8736
- 044-104-9382
- 03-104-9988

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C160, RESET $C000, IRQ $C000.

Status: **read in the code.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C28C. Buttons in `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 13 $8EB3 compares the digits at `$61A2` with seven lists at $8F7A (starts at $8F73; $F0 to $F9 are digits, $FA the dash, $FF the end). A number that is not in the list gives text $9E.

The buttons are tested one at a time; the tests at bank 15 $C2BF only ignore opposite directions.
