# Defender of the Crown (U)

Defender of the Crown (USA).nes

- MD5: 6b82bef45f16c14588193f88d35bb459
- SHA1: ed16b99434a3ddcf693de7ac7675429f727a5135
- SHA256: 4a3f7bfea248cc7bcd874422c5853d7b0b106250b22a91ce62410d145a421140

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0C9, RESET $C000, IRQ $C0DF.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$3A`/`$3B` raw, result in `$04A2`. Bits of the result: Up=01 Down=02 Left=04 Right=08 A=10 B=20 Start=40 Select=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
