# Tenchi o Kurau II - Shokatsu Koumei Den (J)

Tenchi o Kurau II - Shokatsu Koumei Den (Japan) (Rev 1).nes

- MD5: 4f3ffea5867c5fade8f94636346c48e0
- SHA1: ffdcd0d879bd963c5c26eb04bc78a4996f026329
- SHA256: b1171c571f794781f73ea01e4840dae967694a5e880d545676203aa012ec72c3

## Secrets

### Stop the lightning of シバイ (Shibai, Sima Yi)

This is a riddle of the story, not a cheat. The same buttons are used in the [first game](tenchi-o-kurau.md).

At one point of the story シバイ (Shibai) strikes your whole party with lightning, and you wake up in a room with beds. コウメイ (Koumei, Kongming) then explains a plan: seal the lightning in secret, and run away as if he had been killed.

1. Listen to the plan of コウメイ, and have him in your party.
2. Go to シバイ again. He says: しかし なんどきても おなじことじゃ ("But it is the same however often you come").
3. As soon as this text is complete, press **Up, Up, Down, Down, Left, Right, Up, Down**. You have four seconds. After a wrong button, start again from the first **Up**.
4. The lightning does nothing. コウメイ seems to be dead, and シバイ comes out to attack. That is what the plan needs.

With a wrong sequence, or without コウメイ in the party, the lightning strikes and you are back in the room with the beds.

Confirmed in the emulator. (The talk was started by hand at the beginning of the game.)

### Other secrets

No other secret button code was found in the parts of the code that check the buttons.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $EF69, RESET $FFD8, IRQ $F0D6.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 31 $C50C. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stopping the lightning

Text number $0766 (bank 24 $AAC0) is what シバイ says. It ends with a call to bank 28 $BD45:

- needs flag $71 (`$630E` bit 6: the plan was heard), `$6617` not 0 (コウメイ is in the party) and `$6079` not negative (more than one person in the party)
- $BD56-$BD7D: 240 frames for Up, Up, Down, Down, Left, Right, Up, Down (table $BDC5, bank 28 too); a wrong button puts the count back to 0
- right: $BD8D shows the lightning, bit 7 of `$6617` is cleared (コウメイ is out of the party), `$64E1` = $80, `$89` = $1F
- wrong, or one of the three conditions missing: $BD7F, then $BE67 takes the party to map $6F, the room with the beds

In the first release of this game (without "Rev 1") the check is at $BD05 and its table at $BD85. The code is the same.

Seen in MesenCE (26 December 2026): on the first map the talk to the emperor was changed to text $0766 by hand, with `$6617` = $80, `$6079` = 2 and flag $71 set.

| Buttons | Party | Result |
|---|---|---|
| right | with コウメイ | $BD8D ran, `$6617` = 0, `$64E1` = $80; シバイ says that the army of リュウビ is nothing without コウメイ and attacks |
| Left and Right swapped | with コウメイ | $BE67 ran, room with the beds |
| right | without コウメイ | $BE67 ran, room with the beds |

### Result: no secret button codes

There is no other table of buttons.
