# Castlevania III - Dracula's Curse (U)

Castlevania III - Dracula's Curse (USA).nes

- MD5: 561999daa97a1c30c81cab5142a1d672
- SHA1: 0bb28dd9c2f8dfabb3349d1f65407b941ee78435
- SHA256: 085ec6395681c7ebfda19c2986069c21a3d27738cc61ada76249de70a07ed7d3

## Secrets

### Special player names

Enter one of these as your name when you start. It also works for a game with a password. The rest of the name must stay empty; HELP ME has one space.

| Name | What you get |
|---|---|
| **HELP ME** | 10 lives |
| **AKAMA** | the harder second quest, which you otherwise get by finishing the game |
| **URATA** | you start with Syfa as your partner |
| **FUJIMOTO** | you start with Grant as your partner |
| **OKUDA** | you start with Alucard as your partner |

The three partner names work only when you have no partner yet. **Select** changes to the partner.

Confirmed: tried in the emulator.

### Sound test

1. On the title menu hold **A** or **B** and press **Start**.
2. In the SOUND MODE:
   - **Down**: next sound, **Up**: previous sound
   - **B**: play
   - **A**: stop
   - **Start**: back to the title

Confirmed: tried in the emulator.

### Leftover

A stage select of the developers is still in the game, but it cannot be opened with the controller.

## Technical details

Mapper 5, PRG 16x16K, CHR 16x8K. NMI `$E053`, RESET `$E00B`, IRQ `$E11A`.
Status: **from code; the five names, the sound mode and the unused stage select were run in MesenCE.**

Pad routine `$E290`-`$E2D5`: new `$26` (copy in `$F8`), held `$28`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### 1. Sound mode: hold A or B and press Start on the title menu

`$E40F`: on Start, if A or B is held (`$28 and #$C0`) the game goes to state `$0F` instead of
starting. State `$0F` is a `SOUND MODE` screen (`$A190`, bank 12, text at `$A287`):

- Down = next sound, Up = previous (26 entries, table `$A2C1`)
- B = play, A = stop, Start = back to the title

Seen in MesenCE: the first entry is BEGINNING, the next CLOCKWORK, and Start goes back to the title. The names are shown under the logo.

### 2. Five special player names

`$8FFE` / `$9005` (bank 0) compare the 8-character name with a list at `$9057`. The effect is
applied at `$908D`, for new games and for password games.

| Name | Effect |
|---|---|
| **HELP ME** | start with 10 lives instead of 2 (`$35` = `$10`) |
| **AKAMA** | start in the harder second quest, which you otherwise get by finishing the game (`$07F6`, `$B7CE`) |
| **URATA** | start with partner 1, Syfa |
| **FUJIMOTO** | start with partner 2, Grant |
| **OKUDA** | start with partner 3, Alucard |

The rest of the name must be blank; HELP ME has one space. The partner names only work when
there is no partner yet (`$3A` = `$FF`).

Seen in MesenCE with the names typed on the name screen: `$3A` becomes 1, 2 and 3, the matching portrait is shown,
and Select changes to that partner. HELP ME shows P-10 on screen, and AKAMA sets `$07F6` to 1.

### 3. Unused stage select

State 7 (`$8A1C`, bank 0) edits the stage, section, room and character: `$32`, `$33`, `$34`,
`$054E`. Select moves, A adds, B subtracts, Start plays. **No code that sets state 7 was found,
so it cannot be reached with the controller.**

Seen in MesenCE with `$18` = 7 and `$19` = 0 set by hand on the title: a black screen with four numbers and a cursor. After choosing 01, 01, 00
and 02, Start began play in block 2-02.

### Passwords

Entry and check in bank 1, `$B300`-`$B936`. The password depends on the player's name (`$B6CD`).
It holds the stage, partner and second-quest flag, with a checksum. No password is special-cased.
The five names above skip one consistency check (`$B667`).

### Other checks

| Where | What |
|---|---|
| `$E55B` | menu, Select |
| `$F561` | Select in play swaps character |
| `$F6B4` | pause |
| `$B7C7` (bank 10), `$AFE3` (bank 1) | Start skips |

Reset clears RAM; no button check, no warm-boot signature.
