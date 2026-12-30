# Wai Wai World (J)

Konami Wai Wai World (Japan).nes

- MD5: 3b249ad69985c006e4f6b8dd7d1196f4
- SHA1: 094ce8f5849fb2890df04cbe586c40f28bc17a15
- SHA256: 245383464f16b0d674489863c77401b38b1a5a24bc0204c5cffd463d3d45760a

## Secrets

### Give up the current character

1. During play hold **Up + A + B** and press **Select**. You lose the current character at once, and another one takes over.

With two players, player 2 holds the three buttons, but Select must be pressed on controller 1.

Confirmed: tried in the emulator.

### Sound test after the ending

No code is needed.

1. Finish the game and wait until only the Konami logo is left.
2. **Up** and **Down** choose a sound (there are 20), **B** plays it, **A** stops it. No number is shown, so you have to go by ear.

Confirmed: tried in the emulator. (The ending was started there by hand.)

## Technical details

Mapper 23, 8x16K PRG, 16x8K CHR. NMI $C0F9, RESET $C0B7, IRQ $C176

Status: **from code; giving up a character and the sound test were run in MesenCE.**

Pad routine: bank 7 $C7A5. Held $F0/$F1, new $F2/$F3.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: give up the current character

During play, hold **Up + A + B** and press **Select**. The current character is lost at once.

The check is $DA8B. The player holds exactly Up + A + B, and Select must be down on controller 1. It then calls $E973, the same routine that runs when a character falls off the screen ($E429). In a two-player game, player 2 holds the three buttons and Select is still read from controller 1.

Seen in MesenCE, in the laboratory: the current character is lost and the other one takes over (Konami man and Konami lady).

### Secret: sound test after the ending

The last step of the ending (bank 2 $BD74) is a sound test. It needs no code, only finishing the game.

| Button | What it does |
|---|---|
| Up, Down | next or previous entry ($40, 0 to 19) |
| B | plays it |
| A | stops the sound |

Each press must be a single button.

Seen in MesenCE, with the game sent to the last part of the ending by hand: Up and Down change `$40`. The screen shows only the Konami logo and no
number, so you have to go by ear.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $C7CC | Start, Select | title |
| $D038 | Start | pause |
| bank 2 $8E40 | Select | switches $07C5 in the one-player game |
| bank 5 $8079 | D-pad, A | password entry (14 characters) |
| bank 5 $BA72, $B7DD | A, D-pad | bonus games |

The password check at bank 5 $8160 is only a decoder with checksums. No fixed password is compared.
