# Dynamite Batman (J)

Dynamite Batman (Japan).nes

- MD5: 995d2619cf3d59e25ecf7504375033bb
- SHA1: f36296500d685d9fddced74318b6797d88da8638
- SHA256: cc44ef7295a4762258b466f2f2e7d37dc910cb93dd3468e9ba6c091e098cf34d

## Secrets

### Sound test

1. On the title screen choose START.
2. Press **Start** while you hold **A**, and keep holding exactly **A + Start**.
3. The SOUND TEST opens, with BGM, EFFECT and EXIT.

Confirmed: tried in the emulator.

### A password the game never shows

1. On the password screen enter **NXRD**.
2. You start at the same place as with GPZT, the last normal password.

Confirmed: tried in the emulator.

The American version, [Batman: Return of the Joker](../../usa/a-e/batman-return-of-the-joker.md), has the same passwords; its page lists all of them.

## Technical details

Mapper 69, 8x16K PRG, 32x8K CHR. NMI $E1D0, RESET $E2E6, IRQ $E2A9.

Status: **from code; the sound test and NXRD were run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C1ED. `$F5` new, `$F6` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of [Batman: Return of the Joker](../../usa/a-e/batman-return-of-the-joker.md). The PRG ROM is identical. The CHR ROM
differs in 2385 bytes; it holds graphics and also the title and password code.

### Secret: sound test

**Choose START on the title and keep holding exactly A+Start** ($D3C6). The sound test is at bank 6 $9A36.

Seen in MesenCE: SOUND TEST with BGM, EFFECT and EXIT. The two rows count with letters (A, B, ...).

### Secret: a password the game never shows

**NXRD** starts at the same place as GPZT, the last password.

Seen in MesenCE: NXRD is accepted, `$0400` becomes $20 and play begins.

The password check at $6532 (copied from CHR ROM to RAM) and its table of 14 passwords are the same as in the American version. Only
the place of the table differs: $6E43 here, $6E6C there. The American write-up lists all the passwords.
