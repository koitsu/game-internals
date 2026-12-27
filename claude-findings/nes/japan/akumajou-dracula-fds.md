# Akumajou Dracula (J, disk)

Akumajou Dracula (Japan).fds

- MD5: 62ce2cf11cca70f6db84f5e6d7ada1c4
- SHA1: 85977c0dfbbbf4362fb714f663a653f2dd8fc753
- SHA256: 9ca2875719507b2f4c3ae86bfb73a063d8cf0e9061c9ac2f4065512003cfe67d

Akumajou Dracula (Japan) (Rev 1).fds

- MD5: fe739e10ec1f70888a4cac28d8562fae
- SHA1: 3f32767a51c43d3472459240b7cc230dc6a11fd5
- SHA256: 13230b92f0fd5db1d7ceb3b4c6ac7118804491f376cd127503b4ff624d8c1420

Akumajou Dracula (Japan) (Rev 2) (Disk Writer).fds

- MD5: 833803be515dfc970009ac0c90ce6e51
- SHA1: e1b846bd63135fc2aec94234393a0f4b73aca29f
- SHA256: a778c4ce89993ac3799506e36f575befe65d29d21c3a2664e2d224cf8c2b6479

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

This is the same in all three versions. Whether there are special names for the save files was not checked.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.**

Pad routine: the disk system BIOS reads the controllers. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses, in any of the three versions (first release, Rev 1 and Rev 2 for the Disk Writer).
All 39 uses of the buttons are the same in all three. Left+Right held together becomes Right ($813C).

I did not check whether special names exist for the save files.
