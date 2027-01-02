# Michael English Daibouken (J) (disk)

Michael English Daibouken (Japan).fds

- MD5: 52e27306150e9a0a1ffd149b8766b205
- SHA1: 5c7eaf8d0ebdf61aba9b978c9a7841894831c924
- SHA256: b06baa25fe499325391cb012fd8dbef07fe628caa11da76590fc9e3a9dedfed1

## Secrets

### Watch the end picture

1. Switch on and wait for the title screen. It says PLEASE SET DISK B; leave side A in.
2. Hold **B + Select + Start** and press **A**.
3. After WAIT A MOMENT comes the picture of the cats with **SEE YOU AGAIN!!**. It stays there; press **Reset** to play.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### End picture

On the title screen hold **B + Select + Start** and press **A**: `$61A2` = $0C, which loads the end picture.
An earlier version of this file said that the program goes back to the beginning. That was wrong.

The other uses are ordinary: Start, Select, A, B and the D-pad on the page with the names (file 1 $665E to $67A4), the choice of a place ($6A77 to $6ACE and $6F36 to $6F7B), and walking, jumping and B in a level ($724A to $74C3). File 1 $8CFA would add one to `$6209` when A is pressed with Select held, but nothing calls it. Controller 2 is never used.
