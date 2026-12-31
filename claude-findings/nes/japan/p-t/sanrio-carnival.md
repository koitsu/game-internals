# Sanrio Carnival (J)

Sanrio Carnival (Japan).nes

- MD5: e04532cc64ba5f9803e1398fee3603dd
- SHA1: 9ed2bb97085a284721f4bbf33ffebdc225c9a700
- SHA256: 970720f1e0126d3ce41a71ff1a391855ae3dc74b78947ec83c6a2d5cea2a5a38

## Secrets

### Hold A and B on controller 2 in the menus (not confirmed)

On two of the later menu screens the game looks whether **A + B** are held on controller 2 when you press A or Start on controller 1. If they are, it sets a hidden switch, and other texts come later.
What the switches do for the player is not known: in our tries in the emulator these two screens were not reached.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C0BB, RESET $C000, IRQ $C000.

Status: **from code only.** In MesenCE only the course for beginners could be chosen, and the two screens did not come.

One byte for each button: `$40` and `$43` new Start and A on controller 1; `$024E` and `$024F` held A and B on controller 2.

### The two switches

- Bank 1 `$CA82`: when A or Start is pressed (`$43`, `$40`) and `$024E` and `$024F` (A and B on controller 2) are both held, `$0238` = 1; only if `$26` and `$79` are 0. `$CB5B` then shows text `$72` and sets `$02D0` to 6.
- Bank 1 `$CDEA`: the same buttons, `$0235` = 1. It is tested at `$CE42` and `$DD51` (other texts) and at `$EC1F` (skips counters).
