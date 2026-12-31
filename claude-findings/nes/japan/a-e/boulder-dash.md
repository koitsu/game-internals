# Boulder Dash (J)

Boulder Dash (Japan).nes

- MD5: 1594f3c8af12093ccf8f689be65257bf
- SHA1: 00f5c52900c3d85058e09a2772568f5811aac311
- SHA256: 4be0879c915791093d9db48c7ee0ad591f07f6172890ae135e98e7820d995ea7

## Secrets

### Give up

If you are stuck, hold **A + B** for a moment while you play. You lose a life and can try the stage again. This may be in the manual.

Not tried yet: this comes from reading the game's code. The [American version](../../usa/a-e/boulder-dash.md) has the same code.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $A2C7, RESET $FF80, IRQ $A2F3.

Status: **from code.** Nothing was run.

Buttons: `$23`/`$24` held, `$29`/`$2A` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

$C071, counter `$9D`, limit 64 at $C37C. The 24 passwords are ordinary stage passwords.
