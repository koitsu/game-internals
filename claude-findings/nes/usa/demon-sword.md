# Demon Sword (U)

Demon Sword (USA).nes

- MD5: e1707a665e3ece2ee1fff7b3149f4fb1
- SHA1: c213baecd412c9ad3dcb84263b3c8e1944b168ab
- SHA256: d5e44d5691324799f883913e4aace9e9addd7cf92e7807b380d2af2c80764576

## Secrets

### Get a password after Game Over

This does not work after a game over on the first stage.

1. On the game over screen hold **Down** and press **B, A, B, A**. Keep Down held all the time.
2. The screen shows a password and CONTINUE? YES / NO. Choose with **Select** and confirm with **Start**.

Confirmed: tried in the emulator.

### Enter a password

This hidden screen is the only place for the passwords.

1. On the title screen hold **Up** and press **A, B, A, B**. Keep Up held all the time.
2. The password screen opens. **A** enters a letter, **B** goes back. Choose END when you are done.

If the password is wrong, the game says MISS MATCH.

Confirmed: tried in the emulator.

### Leftover

Some test buttons of the developers on controller 2 are still in the game, but they are switched off.

## Technical details

Mapper 1 (MMC1), PRG 8x16K, CHR 16x8K. NMI `$DF2A`, RESET `$FFC0`, IRQ `$DFAB`.

Status: **from code; both codes, entering a password and one developer control were run in MesenCE.**

Pad routine `$E3EA`: held `$1C` (pad 1) / `$1F` (pad 2), new `$1E` / `$21`.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Both codes use the same checker, bank 6 `$A42C`. The first table byte is a direction that must stay held; the next four
are button presses in order. Letting go of the direction starts the code over. Success sets `$49` = `$40`.

### Secret 1: password entry screen

On the title screen, **hold Up and press A, B, A, B**.

- Title handler `$A194` -> `$A1A9`, table `$A46D`: `10 | 01 02 01 02`.
- `$A166` sees `$49` bit 6 and jumps to `$A4BA`, the password entry screen. That jump (`$A16F`) is the only reference to
  `$A4BA`, so the code is the only way to get there.
- On that screen A enters a letter and B goes back. `$A883` checks the password, including its checksum.

Seen in MesenCE: the password entry screen opens, with letters, DEL, arrows and END. The password shown by the continue menu for stage 3 was typed in
here: play starts in stage 3. With one letter changed the game says MISS MATCH and stays on the screen.

### Secret 2: continue menu, with a password

On the game over screen, **hold Down and press B, A, B, A**.

- Game over screen `$A040`, handler `$A0C6` -> `$A0D7`, table `$A472`: `20 | 02 01 02 01`.
- Afterwards bank 7 `$DEEC`-`$DF17` tests `$49`. Start, or waiting for the screen to time out, sets bit 7 and the game
  returns to the title. The code leaves bit 7 clear, and the game opens the screen at `$A709`.
- That screen shows a password for the current progress and offers continue or end. Select switches and Start confirms.
- It needs `$57` (stage) to be non-zero (`$DEF6`). **A game over on the first stage always returns to the title.**

Seen in MesenCE, with the stage set to 2 by hand: the screen shows a password and CONTINUE? YES / NO. YES goes on in that stage. Without the
code, or with the code on the first stage, the title comes back.

The two codes work together: the second shows the password, the first lets you enter it.

### Switched-off developer controls

All of these test ROM byte `$FFDF` bit 7, which is set in this ROM, so they do nothing: controller 2 Left + B freezes and unfreezes the game (`$E5E0`), controller 2 B clears
the stage (`$E5F8`) and controller 2 selection on the item screen (`$B06F`, `$B099`). The extra menu state `$B047` is only
reached when that bit is clear (`$B010`).

Seen in MesenCE with `$FFDF` changed to $7F in the emulator's memory: controller 2 B shows "STAGE 1-1 CLEAR" and the next part starts. Without the change
it does nothing. The freeze and the item screen were not seen.

### Reset

`$E432` checks a text signature in RAM to tell a warm Reset from a cold start. There is no Reset trick.
