# Kamen Rider Black - Taiketsu Shadow Moon (J) (disk)

Kamen Rider Black - Taiketsu Shadow Moon (Japan).fds

- MD5: 4bbe62896bc3e105d82c56dfd9e478a9
- SHA1: a9e7e53cb13da3f8ff1eb27560e4543b6cc2f11f
- SHA256: e7b18ea382d5f9e95e90d8f1823b89417f1ce4632eb1d006938a8e9213132c1c

## Secrets

### Look at later scenes

During a story scene hold **A + B + Down** or **A + B + Up**. By the code the scene is left at once for another one, number 4 (Down) or number 5 (Up). Which scenes these are was not found out.

Not tried yet: this comes from reading the game's code.

## Technical details

Status: **read in the code.** Nothing was run. In MesenCE only the opening and the title were seen; there the buttons did nothing.

Pad routine: the controllers are read at file 6 $83AA. Buttons in `$55`, `$03`, `$56`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

File 11 $A6BA, in a scene that waits: `$56` with both bits of $C0 and Up or Down put 5 or 4 in `$E4` (the number of the scene) and 6 in `$6B`. $A310 chooses between the same two numbers, by the counter `$70`.
