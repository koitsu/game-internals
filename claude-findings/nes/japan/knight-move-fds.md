# Knight Move (J) (disk)

Knight Move (Japan) (Rev 1) (Disk Writer).fds

- MD5: 1eb851f60fc09f3d5b61ea16e13b71c6
- SHA1: ac81cecd0c99cb7657681ad11d530c673941b59f
- SHA256: c7f243b0205d259921282095a9a07119f0ade548da700ab36d6d28e5466f53d7

Knight Move (Japan).fds

- MD5: 0f0d8b304aae0b9881f1170de51e077f
- SHA1: 05309e52a571ae1b9361acbd404edc54474a6ff8
- SHA256: 96fd48e83af146a2bc64a75a57bdd049d546d643bbe0104a4500a637971c04cb

## Secrets

### Clear the best scores

On the screen where you enter your name after a high score, put the cursor on the second choice at the end, hold **A + B** and press **Start**. By the code all names and scores in the list go back to nothing.

Not tried yet: this comes from reading the game's code.

## Technical details

Status: **read in the code.** Nothing was run. In MesenCE the first round was started, but no high score was made.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Files 1 and 3, $8D57: with `$7A` = 1 and `$F7` & $C0 = $C0, $8E6A clears $0700 to $07BF and puts blanks in the names; $B006 follows. `$7A` is changed with Left and Right at $8EDD.
