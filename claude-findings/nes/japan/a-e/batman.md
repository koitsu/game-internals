# Batman (J)

Batman (Japan).nes

- MD5: 19dc15d5448010d8671784929888dbdd
- SHA1: b454b2ba0d18b6e186bfd0a142ca2ebd338cf406
- SHA256: 24a81e6b0ad8796ba1542b18f9c05b585a7fc20aa875c6562606db33363e3b51

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 69, 8x16K PRG, 16x8K CHR. NMI $ECB8, RESET $FFF6, IRQ $EE85.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C879. `$F5`/`$F6` new, `$F7`/`$F8` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

| Where | What it does |
|---|---|
| Bank 1 $86D7, $8712, $871E, $AB3D, $AF38 | Start skips scenes |
| $C7A2, $C81A | Select pauses, Select again continues |
| $DDBF | Start changes to the next weapon |
| Bank 4 $9C0C, $9C12 | Continue menu |
