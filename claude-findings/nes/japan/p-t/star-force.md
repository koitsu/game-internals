# Star Force (J)

Star Force (Japan).nes

- MD5: e3eaf39bde50217e4e9ee3de9273709a
- SHA1: 744c16cc1554f4f85d6bf645732094e92459d928
- SHA256: 97aad70e071aafba70b08955dcbab11dc0df78909aaa76e8b2aeddb6c08d1aba

## Secrets

### Invincible

1. On the title screen hold **A + B + Up + Right** on controller 2.
2. On controller 1 hold **A + B + Up + Left**, and press **Start** as well.

The enemies can no longer destroy your ship, for the whole game.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C012, RESET $C000, IRQ $FFF9.

Status: **read in the code; tried in MesenCE.**

`$0D`/`$0E` held on controllers 1 and 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 0 $C708: `$0E` at least $C9 and `$0D` = $DA when Start is pressed add one to `$CF`. At $DE93, where the ship was hit, a `$CF` that is not 0 skips `inc $A9`.

The American Star Force has no such comparison anywhere in its program.

### Test notes

`$CF` = 1. A ship that nobody steered was still flying after 1000 frames, when the same ship without the code had been destroyed.
