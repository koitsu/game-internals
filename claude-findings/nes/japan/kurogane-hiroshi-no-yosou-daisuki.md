# Kurogane Hiroshi no Yosou Daisuki! Kachiuma Densetsu (J)

Kurogane Hiroshi no Yosou Daisuki! - Kachiuma Densetsu (Japan).nes

- MD5: 87a400ea47d2b3aa5ecfdeee89afceb2
- SHA1: 7103666a2b0fa2ea6b76a40fb7d6ea0c8ff82dca
- SHA256: 9fe14b8f955e5c2ea31140033692d3172841297e468182fea1b6543bc8df9126

## Secrets

### A message from Hiroshi Kurogane

1. In the first menu hold **Select + Start** and press **A**.
2. Kurogane greets you, thanks you for buying the game and presents the people who made it. He ends with "use this cassette for a long time, and everybody make a lot of money".

Confirmed: tried in the emulator.

### Erase the saved data

Careful: your saved data is gone afterwards.

1. In the first menu choose the third line, the saved data. There hold **A + B** on controller 2.
2. Press **Start** on controller 1.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C090, RESET $FFD8, IRQ $C172.

Status: **from code; the message was run in MesenCE, erasing the data was not.**

Pad routine: the controllers are read at bank 7 $EDFC. `$F5`/`$F6` new, `$F1`/`$F2` held.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: a message from Hiroshi Kurogane

**In the first menu hold Select+Start and press A** (bank 7 $CBBD). The game opens screen $37 (bank 2 $B77F).

Kurogane greets you, thanks you for buying the game and presents the people who made it:

| Work | Name in the text |
|---|---|
| Plan | こばやし ともあき |
| Help with the plan | みうら ひろし |
| Design | にき かずみつ |
| Music | よしだ けんじ |
| Program | メイクソフトウェア (Make Software) |
| Characters | Hiroshi Kurogane himself |

He ends with "use this cassette for a long time, and everybody make a lot of money".

Seen in MesenCE: Kurogane greets you and begins to present the staff.

### Secret: erase the saved data

**On the saved data screen hold A+B on controller 2 and press Start on controller 1** (bank 7 $DE82-$DEAB). The three counters at
`$6200` go to 0 and the saved data is gone.

Seen in MesenCE (26 December 2026): with test values written into the three counters at `$6200`, the buttons set them to 0 and the game went back to its title menu. Start alone left them as they were.
