# Downtown - Nekketsu Koushin Kyoku - Soreyuke Daiundoukai (J)

Downtown - Nekketsu Koushinkyoku - Soreyuke Daiundoukai (Japan).nes

- MD5: 0ab372e718c612812855d10ddc08057f
- SHA1: 1f1b4776e4a96067657c20f083cd67dd4e88ec99
- SHA256: db8b1d55f0ff2ada4f8f49d4985fe8efdb5e252d64ba32393fe5135752612a09

## Secrets

### Let the computer play for you

In a game for one player, the computer then also controls player 1.

1. On the title screen do not press Start.
2. Hold **Select + Up** until the title music ends by itself.
3. Start a game for one player.

Confirmed: tried in the emulator.

### See another special scene

Hold **Select + Up** during the title animation. The game then shows a fourth special scene instead of one of the three normal ones.

Tried, but it did not work: on the title screen the game never gets to this check. It must belong to another part of the game, which was not found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF7C, RESET $FFA1, IRQ $E733.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FD19. `$CF` new, `$CB` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: the computer plays for you

**On the title screen do not press Start. Hold Select+Up until the title music ends by itself** ($ED5F, $ED7F).

`$0707` becomes $80. In a game for one player, player 1 is then also controlled by the computer ($D9CE).

### Other checks

| Where | What it does |
|---|---|
| Bank 3 $BCF5 | Not the title screen, as was written here before; which part is not known. Select+Up held chooses a fourth special scene instead of one of the three normal ones |

Seen in MesenCE (26 December 2026): with the code `$0707` = 80 (hex) and the runner of player 1 runs by himself. Without it he stays at the start line.

Seen in MesenCE (26 December 2026): the check at $BCF5 (and the start of that part, $BCDA) never ran in about 10,000 frames of the title screen, with Select + Up held or without.
