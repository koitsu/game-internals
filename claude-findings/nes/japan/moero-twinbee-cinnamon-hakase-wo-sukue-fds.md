# Moero TwinBee - Cinnamon Hakase wo Sukue! (J) (disk)

Moero TwinBee - Cinnamon Hakase wo Sukue! (Japan) (Rev 1).fds

- MD5: ea6e2689f84bc0a823ff97ffd3fc0444
- SHA1: 1ad931e533a6d538556fa0e2b157486c5a1699ed
- SHA256: 701972de28a61624657f6a50da76630018008a6c89e343c9dd63a0194b1e17ab

Moero TwinBee - Cinnamon Hakase wo Sukue! (Japan).fds

- MD5: 6fc4791544a49a07ff71634666b20b6f
- SHA1: 64b5fa6d0fd831ed8cb75bdebcb8ac06b4842ee7
- SHA256: 5f42e070db814f1ae3bbe4d219130cf4c2e071e83f28c06a9f6a092c17b82ba8

## Secrets

### Come back after GAME OVER with three players

1. Play the game for **3 players**. One player has lost the last ship, the two others are still flying.
2. The word for the end of the game stands on the screen for about 4 seconds. The player who is out holds these buttons until it goes away:
   - player 1: **A + B + Up**
   - player 2: **A + B + Left**
   - player 3: **A + B + Right**

The player comes back with 2 ships and a score of 0.

On the disk this comes from reading the code only. The [cartridge](moero-twinbee-cinnamon-hakase-o-sukue.md) has the same code, and there it worked in the emulator.

## Technical details

Status: **read in the code.** The disk was run in MesenCE only up to the story; the trick was not reached.

Buttons: `$F1` held, `$F5` new, one byte for each player. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 5 $86BB: `$56`,x counts 255 frames. Then, when at least two players have ships (`$64`), the held buttons `$F1`,x are compared with C8 C2 C1 at $86E4.
- If they are the same, the player's state `$3B`,x = 0 and $73D0 sets the ships `$38`,x = 2 and clears the score. If not, the state becomes 6: out.
