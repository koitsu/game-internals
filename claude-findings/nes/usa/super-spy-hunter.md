# Super Spy Hunter (U)

Super Spy Hunter (USA).nes

- MD5: d5b1a95d8d8da10ef638d1a3d050ae67
- SHA1: e1408b9f814bceeb3cd12c9df3e7bd2d47adaaab
- SHA256: f01d6e59d07b5426965d79eb6dc356c3b2ce3f0d6ec7319a1431dd219f99e265

## Secrets

### Full power

1. During play press **Up, Up, B, Right, Right, B, Down, B, Down, B, Left, Left, A**.
2. Your weapon goes to its best level. You also get some extras, most likely full armor.

It works once in each game. After a wrong button start again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C5B4, RESET $FFF6, IRQ $C59C.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C797. new `$E9`, held `$E3`; working copy `$EC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: full power

During play press **Up, Up, B, Right, Right, B, Down, B, Down, B, Left, Left, A** (bank 3 $BECD, table $BF1B). What you get:

- the weapon goes to the best level of its kind (`$65`: 0-3 become 3, 5-8 become 8),
- `$66` = 2, `$7A` = 8 and `$7B` = $80, most likely full armor and extras,
- $30 more in `$6C`, up to $7F.

It works **once** (`$0692`) until a new game begins. A wrong button starts the code over.

Seen in MesenCE (26 December 2026): the code changes `$65` 0 to 3, `$66` 1 to 2, `$7A` 4 to 8, `$7B` 40 to 80 and `$6C` 0 to 30 (hex).
