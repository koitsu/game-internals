# Jesus - Kyoufu no Bio Monster (J)

Jesus - Kyoufu no Bio Monster (Japan).nes

- MD5: 1d6195537c8b7abed788ceb9562e4c05
- SHA1: c1271ddcc6b6b2bae990f2b79ad94ea337456bb4
- SHA256: f05148c0cc53c0bf9538ec4350007378b51fa6d661b40f39a0efebe300dcce59

## Secrets

### A joke on the password page

What you get: the password page asks its question in other words. Normally it says あなたの パスワードを おしえてください ("Please tell me your password"). With the trick it says おぬしの かいみょうを かきしるすこと ("Thou shalt write down thy kaimyou"). A kaimyou is the name that a Buddhist gets after death.

1. On the title screen choose **CONTINUE** with **Down**.
2. Press **Start**, then at once hold **Up + Left** on controller 1 until the page appears.

Only the words of the question are known to change. Whether passwords work differently there was not tried.

Confirmed in the emulator.

### Other secrets

No other secret button code was found in the parts of the game's code that check the buttons.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FFD8, IRQ $C006.

Status: **from code; the joke on the password page was seen in the emulator.**

Pad routine: the controllers are read at bank 15 $FCD9. `$3A`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Up + Left on the password page

The title screen sends CONTINUE (`$0013` = 1) to $C1CC, `jsr $D4E1`, which builds the password page with $D6B5. At $D6FD the held buttons in `$3A` are compared with $50 (Up + Left). If both are held, the code jumps to $D740 and leaves out $D706-$D73F, which writes the usual question.

Seen in MesenCE (26 December 2026): without the buttons $D706 ran and the usual question came. With Up + Left held from just after Start, $D706 did not run and the other question came. Letters could be entered as usual.

### Result: no other secret button codes

There is no table of buttons and no counter of correct presses.
