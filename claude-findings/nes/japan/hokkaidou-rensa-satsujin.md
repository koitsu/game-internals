# Hokkaidou Rensa Satsujin - Okhotsk ni Kiyu (J)

Hokkaidou Rensa Satsujin - Okhotsk ni Kiyu (Japan).nes

- MD5: 371bb010dcc98b17ded24356bae3434e
- SHA1: f00c662c4fec9768db5ca52721d3720e39dd44cd
- SHA256: be710e1fbcc74defe874f97aee55451d04eeedf649e0ea157b15b0b64be0047a

## Secrets

### Bet 15 chips at once

In the blackjack game against Shun you can bet 15 chips, although he says that 5 is the most.

1. Have at least 15 chips. Both of you start with 15.
2. Hold exactly **B** on controller 2.
3. While you hold it, choose the 5-chip bet (5まい).
4. Shun answers "15まい ですね" ("15 chips, then?").

One round can now end the game.

Confirmed: tried in the emulator. (The card game was started there by hand.)

### Go on playing after you stop

1. Stop the investigation and get your password. You now see the snowy coast with the game's title and つづく ("to be continued"). This screen comes only when you are past the first places of the story; before that you go back to the title.
2. Press **A + Select** on controller 1 and **Up** on controller 2, all in the same moment.
3. The picture fades out and you go on from the start of the current place, without typing the password.

Confirmed: tried in the emulator. (The place in the story was set there by hand.)

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C2A7, RESET $FFD8, IRQ $FFFF.

Status: **from code; both secrets were run in MesenCE.**

Pad routine: bank 15 $C4A7. `$17`/`$18` new, `$19`/`$1A` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: bet 15 chips at once

**In the blackjack game against Shun, hold exactly B on controller 2 while you choose the 5-chip bet (5まい).** You need 15 chips or more (bank 8 $BE75).

You then bet 15 chips instead of 5 (bank 15 $F918), although Shun says 5 is the most you can bet. You both start with 15, so one round can end the game.

Seen in MesenCE: Shun answers "15まい ですね" (15 chips, then?), and losing that round took the player from 15 chips to 0, which ended the game. Without controller 2
the same choice cost 5 chips. I started the card game's own script by hand from the first scene; I did not play up to it.

### Secret: go on playing after you stop

**On the "to be continued" screen press Up on controller 2 and A+Select on controller 1 in the same moment** (bank 9 $B3C4).

This is the snowy coast with the game's title and つづく, shown after you stop the investigation and get your password. Normally it waits there until
you reset. With the code you go on from the start of the current location, without typing the password.

All three must be new presses in the same frame. The screen only appears once you are past the first locations (location number `$2F` of 7 or more, $F381);
before that, stopping takes you back to the title screen.

Seen in MesenCE: with the code the picture fades out and the game goes on with the scene in which Yamabe meets you in Hokkaido and introduces Shun. A+Select
without controller 2 does nothing. Set by hand: the location number (7), and the jump to the script that stops the game.
