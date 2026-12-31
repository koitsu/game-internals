# Section-Z (J) (disk)

Section-Z (Japan).fds

- MD5: 068af7ea21cce8574f1c835c579571ae
- SHA1: ad890993e617150854a07d56c7c7c70607643a33
- SHA256: 96ec0a50ba267f693ebb0479fecc13a575aee21d3bbb300cc8c1d7be62ff57c9

## Secrets

No secret that can be reached was found.

### Leftover: room select on controller 2 (cannot be opened)

The room select of the makers is still on the disk, but no part of the program starts it. It is the same as in the American cartridge.

## Technical details

Status: **read in the code; the room select is never called.** Nothing was run.

The disk system BIOS reads the controllers: `$F5`, `$F6` new, `$F7`, `$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Room select

- File 8 `$803C`-`$80B9`: controller 2 new (`$F6`): B changes `$5E` (0-2), Up and Down change the room `$5F` (0-19), Right starts there. It prints both numbers. No jump, call or table entry with this address was found.
- File 8 `$9A74`: A or B held on controller 2 (`$F8` AND `$C0`) sets `$57`, `$58` and `$59` to 1. Nothing was found that reads these three.
- The American version has the same routine at `$D0E5`, also without a caller (`usa/p-t/section-z.md`).
