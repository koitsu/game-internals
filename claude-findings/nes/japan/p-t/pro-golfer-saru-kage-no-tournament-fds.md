# Pro Golfer Saru - Kage no Tournament (J) (disk)

Pro Golfer Saru - Kage no Tournament (Japan).fds

- MD5: 3e1fa35a8a91571e18f811c71c103341
- SHA1: badade6842bc124208fd971ccfaec86c6f0cfb6a
- SHA256: 817839fef36e89be0441cc093578f1dbf02e2bd088d4296eeb6d8bc7fff7937f

## Secrets

### B on controller 2 ends a scene (not confirmed)

While you play golf, **B** on controller 2 sets the same mark that the game uses to leave a scene. It is probably a test button of the makers that ends the hole or the scene at once.
In our tries in the emulator the golf part was not reached.

## Technical details

Status: **from code only.** In MesenCE only the title and the name screen were reached.

The disk system BIOS reads the controllers: `$F5`, `$F6` new (controllers 1 and 2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### B on controller 2

- File 5 `$AB69`, in the interrupt routine of the golf part: `$F6` (controller 2 new) AND `$40` sets `$13` to 1.
- The loops at file 5 `$A7D1` and `$A852` and file 4 `$91F7` and `$9216` end when `$13` is 1.
- File 16 `$C08F`: A on controller 1 or on controller 2 does the same thing there, so controller 2 is not special.
