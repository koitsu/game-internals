# Raid on Bungeling Bay (J)

Raid on Bungeling Bay (Japan) (En) (Rev 1).nes

- MD5: ca5c59737a013b3c47cc9b69723b99cd
- SHA1: 907c1b544a43b9d60922c60e0cd3ff4a2a5ca57a
- SHA256: 46e976cc2d166906dfc796b2f3557de3552f84f054061c80ea74a1df63fd2ec1

Raid on Bungeling Bay (Japan).nes

- MD5: 695802ea22d071d78f256a86aa655cf4
- SHA1: c1fa214b668bc9f3a30af0797291a26a8a8b3f96
- SHA256: 9d0a7db675ed190986570f3f6f1baa1d053aef291e32c0339f0feb16bf314dc4

## Secrets

### BY KIKU

A hidden credit on the title screen.

1. Wait until the demo begins to play.
2. Hold **B + Up**, then press **Select** as well and hold all three. The title screen comes back.

At the bottom there is now one more line: BY KIKU.

Confirmed: tried in the emulator.

### Make noise at the enemy

With two players (2 PLAY), noise in the **microphone** of controller 2 helps the enemy. A small picture of a microphone appears at the top, and when the noise goes on, the guns on the ground fire all the time.

There are no such guns in the first round; they come later.

Confirmed in the emulator. The guns were put into the first round by hand.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C04C, RESET $C000, IRQ $C2C4.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$50`/`$51` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Credit: $C781 (Rev 1) or $C77D (first release) `eor #$68`, while the title is drawn; $D129 leaves the demo.
- Microphone: $D03A reads bit 2 of $4016 and raises `$DF`; from $40 on $DC8A lets the guns fire.

Seen in MesenCE: BY KIKU in both releases.

- `$BE` is the lowest place in the list for these guns ($CA72, up to $6E). It is $6E at the start, so there is none; $D876 changes it later.

Seen in MesenCE (31 December 2026): over an island with `$BE` = $60 written by hand. With noise `$DF` rose to 81, the part at $DCAE ran 60 times and shots were made 30 times ($DC39). Without noise neither ran in the same time.
