# Gekitou Stadium!! (J)

Gekitou Stadium!! (Japan).nes

- MD5: 61594fb47b78ab5a23559ae9ab48858a
- SHA1: 1d34705a74d20936c17cfce1dcbc869f6a390b5c
- SHA256: 581840bda7be5fce4484f9a112b9e250ac1f8d8412490926ee14821b5c30cc27

## Secrets

### Girls' teams

You need two controllers.

1. Hold **Up + Left** on controller 1 and **Down** on controller 2.
2. Switch the console on or press **Reset** while you hold them.

All players are now girls, with other pictures and other names. It does not matter which controller has which button, as long as Up, Down and Left are held.

Confirmed: tried in the emulator.

No other secret was found in the places that the script had marked as unusual.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FFD0, IRQ $FFD8.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $C23A. Buttons: `$15` / `$16` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Girls' teams

Bank 7 $C0F2, the same code as in the American version, [Bad News Baseball](../../usa/a-e/bad-news-baseball.md): the buttons of both controllers together, `and #$EE; cmp #$0E`, store 1 in `$71`.

Seen in MesenCE: `$71` = 1 and girls' names in the list of a team.

### Other checks

- Bank 6 $B12A: exactly A + Down held on the controller of one team picks another picture for a player on the field. It looks like part of the play and was not tried.
- Bank 6 $972E is a search in the list of players, not a list of buttons.
