# Youkai Club (J)

Youkai Club (Japan).nes

- MD5: 6d7ec74552dda3f59926a0586136fd67
- SHA1: 52acff881dc8b305dec29eb8f9ccfb179b542806
- SHA256: 8b40a27c499216f874bbce9b7b8e693c38600f33e9f5614da599d9d21b39bae4

## Secrets

### Start at stage 2 or 3

On the title screen press **Start** and then at once one of these, before the game begins. They must be the first four buttons after Start:

- **Up, Up, A, Right**: stage 2
- **Up, Left, B, Up**: stage 3

Confirmed: tried in the emulator.

## Technical details

Mapper 140, 8x16K PRG, 4x8K CHR. NMI $9136, RESET $8000, IRQ $917E.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $B15D. new `$3E`, held `$3C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: start at a later stage

On the title screen press one of these as the **first four** presses (bank 0 $8A54):

| Buttons | Start at |
|---|---|
| Up, Up, A, Right | stage 2 (`$03C4` 0 → 1) |
| Up, Left, B, Up | stage 3 (`$03C4` 1 → 2) |

The normal start gives `$03C4` = 0 ($88DD). There are only two such codes.

Seen in MesenCE (26 December 2026): right after Start, the two codes led to STAGE 2 YOKAI NO MORI (`$03C4` = 1) and STAGE 3 KUMO NO KAIROU (`$03C4` = 2). The code is read only after Start was pressed (`$66` = 1), in the moment before the game begins.
