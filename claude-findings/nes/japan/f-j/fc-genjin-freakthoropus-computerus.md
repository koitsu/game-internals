# FC Genjin - Freakthoropus Computerus (J)

FC Genjin - Freakthoropus Computerus (Japan).nes

- MD5: 6b470175b31aca0e0dcae7d900ab5eb6
- SHA1: 5adf44b56654c7557574170a7ac1d12972de5c38
- SHA256: 8bca105727c46896a52659009f254c1789c28b8985c923c31f1f2e6a79a472f6

## Secrets

### Stage select and sound test

1. Wait until the title screen says PUSH START BUTTON.
2. Hold **A + B + Select + Down + Left** and press **Start**. A screen with ROUND opens.
3. **Left** and **Right** choose the stage. **Up** starts there.
4. **Select** opens the sound test: **A** and **B** choose, **Start** plays, **Select** goes back.

Confirmed in the emulator: both screens open. The buttons on them come from reading the game's code.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C19A, RESET $FF80, IRQ $C281.

Status: **from code, compared with the American version, and run in MesenCE.**

Buttons: `$35` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 6 $85D4: `$35` = $6F sets `$52` to 1. Bank 0 $809D then opens the menu at $8377 (buttons $8725, sound test $8770). The test comes only after the title animation. The same as in [Bonk's Adventure](../../usa/a-e/bonks-adventure.md).

Seen in MesenCE (26 December 2026): `$52` = 1, the screen ROUND A1-1S came, and Select added the sound number.
