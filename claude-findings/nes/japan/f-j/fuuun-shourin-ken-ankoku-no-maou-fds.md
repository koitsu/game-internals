# Fuuun Shourin Ken - Ankoku no Maou (J) (disk)

Fuuun Shourin Ken - Ankoku no Maou (Japan).fds

- MD5: 975a0d27f1b0b104bccf04eef3b7476d
- SHA1: f6767d23869691a38425e8989f141fb1eadd9ff2
- SHA256: 75f7bb7df660ab4ac20ac07a5991cb185850d1c6fb92decda3d45e7258913a84

## Secrets

### 3D glasses

1. Wait for the title with the two choices.
2. Hold **A** on controller 1 and press **Start**.

In the fights the game now sends a signal to 3D glasses in every picture, first for one eye and then for the other, and moves parts of the picture a little to the left and to the right. You need the 3D glasses of the Famicom to see anything of it. Without them the picture only shakes. The game does not tell you that the mode is on.

Confirmed in the emulator: the mode goes on and the signal changes in every picture. The effect through real glasses was not seen, and we do not know if the manual tells about it.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: file 0 $6288. Controller 1: `$10` held, `$14` new. Controller 2: `$15` held, `$19` new.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### 3D mode

All in file 0. $6C49, on the title: when Start is new (`$14` bit 3), $6C56 looks at A (`$10` bit 0) and sets `$C6` to 1. Only the start of the program sets it to 0 ($60B7).

- $74CA, in the fights: if `$C6` is not 0, `$C7` changes between 0 and 1 in every picture, and `$C8` to `$D2` get one of two lists of small distances, to one side or to the other.
- $619F, in every picture: if `$C6` is not 0, `$C7` * 2 is written to $4016. This is the bit that chooses the eye.
- $6269 keeps the bit while the controllers are read.

Seen in MesenCE (1 January 2027): A + Start gave `$C6` = 1, and in the first fight `$C7` was 1, 0, 1, 0 in four pictures in a row. Control with Start alone: `$C6` = 0, and `$C7` was 0 in all four.

The other uses of the buttons are ordinary: the title (Select, Up, Down), moving and fighting ($7607, for player 2 $85C5), Select for the weapon or technique ($738D), Start for the pause ($73D5) and the choice after a game over ($CDFD).
