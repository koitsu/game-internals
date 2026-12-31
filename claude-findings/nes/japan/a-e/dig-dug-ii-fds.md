# Dig Dug II (J) (disk)

Dig Dug II (Japan) (Disk Writer).fds

- MD5: a6a9f990077d710a484fc90d3fe0e37f
- SHA1: d702e64d9329e07a7eba2084ea274920e11598a0
- SHA256: 0f37b6366d356fc9d6041e0c5a5663c224ac79ce1b9d567551573e6a506cd26b

## Secrets

### Lives that never run out

The word HERANAI ("does not go down") from the cartridge version is still here, but it is very hard to reach. This is what the program wants, at the last GAME OVER:

- player 1 has exactly 200 points,
- the round is 15,
- **A** is held on controller 1 and **B** on **controller 2**, and nothing else.

It should be possible with two players: player 1 stops at 200 points, and player 2 plays to round 15 and loses the last life there.

Partly confirmed: with the points and the round set by hand, the game accepted the buttons in the emulator. Nobody has done it in a real game.

The round select of the cartridge version is not here.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$2E`/`$2F` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

File 2 $C703, in the state `$0243` = 5: `$04` = 2, `$05`-`$09` = 0, `$0259` = $0E, `$2E` = $01, `$2F` = $02. It raises `$05F4`; $9DC2, $A688 and $B08E then do not take a life, and $D5ED prints the word.

Seen in MesenCE: `$05F4` = 1 with the values set by hand.
