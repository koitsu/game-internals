# Snow Bros. (J)

Snow Bros. (Japan).nes

- MD5: 074f1822da84fde48aabb18199604d50
- SHA1: 5d3158d81ba732fe3f4ef3a1532ead28a8e8a046
- SHA256: ccedd34cfb713b9739456f926f77f48877aae23a33d52ec79bde715e28ef3ad6

## Secrets

### Time mode

Timed games with a short list of stages.

1. On the title screen, while it says PUSH START, press **Select**. The screen TIME MODE SELECT opens.
2. Choose NOMAL (sic, the normal game), 2 MINUTES, 3 MINUTES or 5 MINUTES with **Up** and **Down** and press **Start**.
3. Start the game from the title. A clock counts down on the screen.

The American version needs a long button code for this.

Confirmed: tried in the emulator. (With 2 MINUTES.)

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C246, RESET $FFD8, IRQ $C0C0.

Status: **from code, compared with the American version, and run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C720. Buttons in `$1D`, `$10`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

$A27C (bank 6): on the title Select ($20) sets the screen number `$0353` to 6, the time mode screen. The button list of the [American version](../../usa/p-t/snow-bros.md) (Up, Up, Right x8, Down, Down, Left x8) and its compare routine $A5DB are still in the ROM, but nothing calls them.

Seen in MesenCE (26 December 2026): Select opened the screen, 2 MINUTES gave a game with a clock at 01:59.
