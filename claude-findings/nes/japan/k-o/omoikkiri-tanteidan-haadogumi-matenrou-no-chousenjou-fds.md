# Omoikkiri Tanteidan HaadoGumi - Matenrou no Chousenjou (J) (disk)

Omoikkiri Tanteidan HaadoGumi - Matenrou no Chousenjou (Japan).fds

- MD5: 25800b94291b05910db6e24b50dd9deb
- SHA1: a08c081d01e3d3d57e6eee61fd48b8310c183491
- SHA256: ef4ca55b8933f749b1eed53f6bcaa8b009d01e9c079148745df143ebfcb0303a

## Secrets

No secret that can be reached was found.

### Leftover: B on controller 2 (cannot be used)

A small part of the program lets **B** on controller 2 switch something on and off during the game, but nothing ever starts it.

## Technical details

Status: **the button checks were read in the code; the routine for controller 2 is never called.** Nothing was run.

The disk system BIOS reads the controllers: `$F5`, `$F6` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Controller 2

- File 27 `$A74E`-`$A770`: B new on controller 2 (`$F6`) sets `$046B` to 1, or back to 0 (then `$10` and `$24` are cleared too). No call of `$A74E` was found.
- `$046B` is set by the game itself at other places; Select on controller 1 only works while it is 0 or 4 (file 32 `$887B`).

### One more choice on the title

`$07FF` not 0 lets you choose with Up and Down on the title (`$072F`; file 1 `$8981`, `$89C7`, `$89EA`, file 2 `$CE01`). Where the game sets it was not found; it looks like a mark for a game that was played before.
