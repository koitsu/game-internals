# Toki no Tabibito - Time Stranger (J)

Toki no Tabibito - Time Stranger (Japan).nes

- MD5: f7834d69d45bfd48bbecd9fa69419d17
- SHA1: d958741a16dbaf2e91d38e4bb85575bba3ddc84a
- SHA256: 6ff36307cf7ef750154926f62f1858dd5faa0be051af9f66ed2074bec70e408e

## Secrets

### Scene select

1. On the title screen hold **A + B** and press **Start**. Keep A and B held until the story begins.
2. Let go, then press **Select**. A small number appears at the right side.
3. Change the number: **Right** and **Left** one step for each press, **Up** and **Down** quickly while you hold them.
4. Press **A**. The game jumps to the scene with this number.

Confirmed: tried in the emulator. Number 03 opened another scene. The numbers that have a scene were not listed; a wrong number may stop the game.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C036, RESET $C000, IRQ $C151.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $C121. Buttons in `$E2`, `$E4`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- $CB3E calls $CD7D when a game begins: `$E2` (held) AND C0 = C0 sets `$07FC` = 80. $CAEE clears `$07FC` and `$07FB`.
- $CD8B runs in every frame of the game (called at $CB82 and $CD47). When bit 7 of `$07FC` is set, Select (`$E5`, pressed) sets bit 0. Then Right (`$E5`) or Up (`$E2`) adds 1 to `$07FB`, Left (`$E5`) or Down (`$E2`) takes 1 away, $CEC4 draws the number, and A copies it to `$57` (the scene), clears `$5A` and sets `$07FC` = 80 again.

### Seen in MesenCE

`$07FC` = 80 after the start and 81 after Select; three times Right: `$07FB` = 03; A: `$57` = 03 and a new text.
