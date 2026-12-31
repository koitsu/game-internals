# Gall Force - Eternal Story (J) (disk)

Gall Force - Eternal Story (Japan).fds

- MD5: c4cbce33b4ba2968eb45afbb6f03850b
- SHA1: 0b23304cad5b64c338801b4c6da2eb45bf6818df
- SHA256: 6dc17002699e34b93fae32659109a5c57228444d0d910eb589df6219124b35ce

## Secrets

### Call a helper with controller 2

During play press **B** on **controller 2**. A small ship comes in from the bottom of the screen. Each one costs 1 from the last number at the bottom right, which starts at 3.

Confirmed: tried in the emulator. The same button on controller 1 did nothing at that moment.

Do not make noise in the microphone of controller 2 while you do it: then the button does nothing. That part is from the code.

## Technical details

Status: **read in the code; tried in MesenCE.**

Buttons: `$12` / `$13` held (controller 1 / 2), `$14` / `$15` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. Pad routine: file 4 $8C15.

### Code

- File 4 $9945 (called during play from $98F9): if bit 2 of $4016 (microphone) is 0 and `$15` and 40 (B new on controller 2), `$E9` = 1 and $A65F runs.
- $A65F: only when `$E8` = 0 and `$DF` (the stock) is not 0. It looks for a free place, puts the ship there and takes 1 from `$DF`. $88C3 adds 1 to `$DF`, up to 99.
- Controller 1 gets to the same routine by $995A: `$A4` must be 2, then B with a direction ($9990).

### Seen in MesenCE

B on controller 2: `$DF` went from 3 to 2 and the ship came. B on controller 1, alone and with each direction, at the start of the game: `$DF` stayed 3.
