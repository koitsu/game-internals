# I Love Softball (J)

I Love Softball (Japan).nes

- MD5: f235bcc9912a392014d77cf0dfc0f9e1
- SHA1: 6a3f54e6ec1355675516bc105a828c5f94d463db
- SHA256: 4818cac4b73b037b8ba9058a1b1ae2759d621e17dbb10c664cec7e993b0b4062

## Secrets

### Other pictures of the players

You need two controllers.

1. While you switch the console on or press **Reset**, hold **A** on controller 1 and **B** on controller 2.
2. On the title screen hold **Select** and press **Start**.
3. The large batter and pitcher use another set of pictures. What they look like is not known yet.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFB0, IRQ $0700.

Status: **from code.** Nothing was run.

Buttons: `$29`/`$2A` new/held of controller 1, `$2B`/`$2C` of controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $CCEB: `$2C` = $40 and `$2A` = $80 raise `$49`. Bank 6 $80CB: with it, `$2A` = $30 raises `$F6`. $CE8A and $F224 then load the graphics banks $0E/$0F.
