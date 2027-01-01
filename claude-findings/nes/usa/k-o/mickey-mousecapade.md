# Mickey Mousecapade (U)

Mickey Mousecapade (USA).nes

- MD5: d634a9b11b464bc2a6c452baf5a57f3e
- SHA1: c37aa6acfcd64eb51e93e77881babc8c06779bee
- SHA256: 9fd557ada52750339c10c47347bb8a2d460efa1a4fd724ae08707275808883c5

## Secrets

### Choose the stage

1. On the title screen hold **Select** and one direction, then press **Start**.
2. Keep all three pressed until the picture changes (about a second and a half).

| Direction | You start in |
|---|---|
| Right | the ocean |
| Left | the woods |
| Down | the pirate ship |
| Up | the castle |

With Select alone the game begins in the first stage, as usual. By the code, the game goes back to the title when you have finished the stage that you chose.

Confirmed: all four directions tried in the emulator. The return to the title is from the code only.

### Continue after GAME OVER

On the GAME OVER screen hold **any direction** and press **Start**. You go on in the stage where you lost, with new lives. With Start alone you go back to the title.

Confirmed: tried in the emulator in the first stage and in the castle, where GAME OVER was forced by hand.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8003, RESET $8000, IRQ $8078.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 0 $804F. Buttons in `$57`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running. The word is KIKU, as in the [Japanese version](../../japan/k-o/mickey-mouse-fushigi-no-kuni-no-daibouken.md).

### The choice of the stage

- Bank 1 $DE4B, after Start on the title: if Select ($20) is held in `$57`, the lowest direction bit gives a number, Right 1, Left 2, Down 3, Up 4. It goes to `$B6`, with `$C3` = $0C, `$BC` = 2 and `$07FE` = 1.
- Bank 0 $926B and bank 1 $D959: with `$07FE` not 0 the game goes to the title ($91C1) after the stage.

Seen in MesenCE (31 December 2026): `$B6` = 1, 2, 3, 4 and the signs or pictures of these stages. Control run with Select alone: `$B6` = 0. A short press of Start is not enough, because the buttons are read after the picture has faded.

### The continue

Bank 1 $D7C4 shows GAME OVER and waits about 540 frames for Start ($D807). $D819: if a direction is held (`$57` and $0F), `$07F4` = 1. Bank 0 $9279 then goes to $91C9: `$C1` = 4 (the lives), and `$B6` and `$C3` stay.

Seen in MesenCE (31 December 2026), in the castle (`$B6` = 4); `$C1` was set to 0 by hand, and a few bytes of the program were changed in the memory of the emulator so that GAME OVER came at once. They were put back before the result. Up + Start: `$07F4` = 1, `$B6` = 4 and the castle again. Control run with Start alone: `$07F4` = 0 and `$B6` = 0.

The [Japanese version](../../japan/k-o/mickey-mouse-fushigi-no-kuni-no-daibouken.md) has both.
