# Chuuka Taisen (J)

Chuuka Taisen (Japan).nes

- MD5: 939ff67c17aa8f68e0778302e54f6f1f
- SHA1: a50ef0669df0141ca73ff8674bc3ad9b4a6c0cb4
- SHA256: 6c8c4c77789b5caf623ef5f1a1bbaf7902eb3818ccf4aa5b455a1a3edb1b6271

## Secrets

### Hidden settings

1. Wait until the title is complete and PUSH START BUTTON is shown. Do not wait for the demo.
2. Hold **B + Up + Left** and press **Start**. Let go of everything.
3. Press **Select**, **B**, **Left**, one after the other. A wrong button starts the normal game.
4. A menu appears: GAME LEVEL (EASY, NORMAL, HARD), PLAYER STOCK (your lives), POWER SELECT (ON, OFF) and EXIT. **Up** and **Down** choose a line, **Select** changes it, and **Start** on EXIT leaves.

With POWER SELECT on, pause the game and press **B** to choose your special weapon.

Confirmed: tried in the emulator. (The menu was seen; the weapon in the pause comes from reading the code.)

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C0C8, RESET $FFD9, IRQ $C0C7.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$07` held, `$08` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 6 $98B1 `and #$4A; cmp #$4A`; then three presses from the table $98F6; menu at $94AC. It needs `$03E2` = 1 (the logo has arrived). Stock `$AE`, level `$30`, weapon select bit 1 of `$CF`; in the pause bank 0 $813F steps `$A3`.

Seen in MesenCE: the menu.
