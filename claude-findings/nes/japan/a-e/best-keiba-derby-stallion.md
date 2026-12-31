# Best Keiba - Derby Stallion (J)

Best Keiba - Derby Stallion (Japan) (Rev 1).nes

- MD5: 38e7d92b22f9fe2c9c08fd1e5822f864
- SHA1: 0c515dd1e6b806d560f48556f7be411db7582d92
- SHA256: c90f56bff458ae510b7838cb31adb99429a248c423025a7d8782e9090e93005e

Best Keiba - Derby Stallion (Japan).nes

- MD5: 1fef8285af23ec68673d0706fcc6109f
- SHA1: 2a509dafc06037ab0eccd7e8c06e1094c7151837
- SHA256: 3c0cc6d1f9107d2acf2dcb5b1f3ede054bed49c366bbb91aed6d640afc3aeda8

## Secrets

All of these need two controllers. The later game [Derby Stallion - Zenkoku Ban](derby-stallion-zenkoku-ban.md) has similar ones.

### See the ending

1. Leave the title screen alone until the demo begins.
2. Hold exactly **B + Up** on **controller 2** while the demo race begins. Do not touch controller 1.

After the race you see the ending: a row of banners with the names of the big races, and congratulations.

Confirmed: tried in the emulator.

### Picture viewer

1. On the title screen hold **Right** on **controller 2** and press **A** or **Start** on controller 1.
2. The **D-pad** goes through 32 pages with the graphics of the game. Each page also starts a tune.
3. **A** stops the music, **B** starts the game again.

Confirmed: tried in the emulator. (That the viewer opens; the single buttons come from reading the code.)

### Hidden numbers of a horse

1. Go to your ranch (牧場) and open the page of one of your **young horses** with **A**. (It does not work with the mares.)
2. Hold exactly **B + Right** on **controller 2** and press **A** on controller 1.

The page is replaced by a list of the numbers that the game keeps for this horse: SPD, STM, GUT, STB, POP, GRW, DRT, HLT and REG.

Confirmed: tried in the emulator. The young horse was put on the ranch by hand, so its numbers were all 0.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8000, RESET $FFC0, IRQ $8003.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$2C`/`$2D` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Ending: bank 2 $80EF `lda $2D; cmp #$12`, screen at $EA6D.
- Viewer: bank 1 $84C1 `lda $2D; bmi`, loop at $ED2E. Pages change through $DFFF.
- Horse: bank 1 $88AE `cmp #$82`, screen at $ED7F, list $ADF2. It is reached from the ranch ($869D) for the places 0 to 9 of the list `$6115`, the young horses.

Bank 0 is at $8000, the others run at $C000. The addresses are the same in Rev 1.

Seen in MesenCE (first release): the viewer and the ending.

### Emulator notes (December 2026)

Save RAM $6115 set to 0A by hand (the horse in the first place), then ranch, A, and A with B + Right held on controller 2: $ED7D runs and the list appears. The next A goes back to the ranch.
