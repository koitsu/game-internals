# Hudson Hawk (J)

Hudson Hawk (Japan).nes

- MD5: e5e13ad0b1356bff4b7ec7341861118a
- SHA1: daae74f6aee3db9e58fc625d17cada34ef0bde8f
- SHA256: ebc57ff6cd7a4455ef15ed8f8197a8a77e1d37b743b1c37776f492003670e8f9

## Secrets

### Endless lives

1. On the title screen press **Up, Up, Left, Left, Right, Left, Down, Select**. A sound plays.
2. Start the game. You no longer lose lives.

It is the same code as in the [American version](../../usa/f-j/hudson-hawk.md).

Confirmed: tried in the emulator. (The deaths were set off by hand.)

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C010, RESET $FE52, IRQ $C013.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $F8DC. new `$16`, held `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: endless lives

On the title screen press **Up, Up, Left, Left, Right, Left, Down, Select** (bank 6 $80D8, table $811F). A sound plays and `$F6` = $FF.
In the [American version](../../usa/f-j/hudson-hawk.md) that value stops the game from taking away lives. It is at the same place in this ROM ($C75B).

Seen in MesenCE (26 December 2026): in the first level the hero was killed twice by hand (`$044B` = $80). With the code `$F2` (lives) stayed 5; without it it went to 4 and 3. The place is $C75B, the same as in the American version: `lda $F6` / `bmi` skips `dec $F2`. The sound was not checked.
