<div align="center">

![](./.screens/logo.png)

**Swap keyboard characters with unicode variants that look the same.**

</div>

```
Pay attention to the letters in this line
Р𝖺y а𝗍𝗍eոtіon to 𝗍he Ⲓett𝖾гs i𝗇 𝗍𝗁ⅰꜱ l𝗂ne
```

Every variant was rendered next to the real character, scored on how closely the shapes match, and then picked by eye. There are two sets, because a character that blends in on a web page can look wrong in a terminal:

| Set        | Compared against                           | Variants |
| ---------- | ------------------------------------------ | -------- |
| `WEB`      | Proportional fonts *(browsers, apps)*      | 350      |
| `TERMINAL` | Monospace fonts                            | 349      |

Every variant in both sets is a single column wide, and none are right-to-left.

## Install
```shell
git clone https://github.com/acidvegas/confusables
pip install ./confusables
```

Requires Python 3.12 or newer. There are no dependencies.

The `confusables` package on PyPI is a different project, so install this one from the repository.

## Command line
```shell
confusables 'Hello World'               # Replace everything that has a variant
confusables -c 50 'Hello World'         # Give each character a 50% chance of being replaced
confusables -t 'Hello World'            # Use the terminal set
cat notes.txt | confusables             # Read from stdin
confusables -r 'Hеllо Wоrld'            # Turn it back into plain ASCII
confusables -l                          # Show every variant
confusables -l 'abc'                    # Show the variants for a, b, and c
```

| Option             | Description                                                |
| ------------------ | ---------------------------------------------------------- |
| `-c`, `--chance`   | Odds of each character being replaced *(0 to 100)*         |
| `-l`, `--list`     | Show the variants for the given characters, or for all     |
| `-r`, `--restore`  | Turn the variants back into plain ASCII                    |
| `-t`, `--terminal` | Use the variants that match in monospace fonts             |
| `-v`, `--version`  | Show the version                                           |

## Library
```python
from confusables import TERMINAL, WEB, confuse, restore

confuse('Hello World')                 # Replace everything that has a variant
confuse('Hello World', chance=0.5)     # Give each character a 50% chance
confuse('Hello World', terminal=True)  # Use the terminal set
restore(confuse('Hello World'))        # 'Hello World'

WEB['a']                               # The variants for a single character
```

## Good to know
- `$`, `%`, `&`, and `@` have no variants. The only close matches are double the width and leave a visible gap.
- A few variants are shared by `I` and `l`, or by `0` and `O`. Restoring guesses from the character before it, so a word that starts with `l` can come back with an `I`.
- Restoring also changes real Cyrillic or Greek letters that look like ASCII, so only use it on text that should be English.
- How a variant looks depends on the fonts installed. The rarer scripts can show up as an empty box on some devices.

## Variants
<details>
<summary>Show the full table</summary>

Spaces are replaced too, but they are left out here because you can not see them.

| Character | Web | Terminal |
| --------- | --- | -------- |
| `!` | ǃ ⵑ | ǃ ⵑ |
| `"` | ʺ “ ” | ʺ “ ” |
| `#` | ⵌ | ⵌ |
| `'` | ʹ ʼ ‘ ’ ꞌ | ʹ ʼ ’ ꞌ |
| `(` | ❲ ⟮ | ⟮ |
| `)` | ❳ ⟯ | ⟯ |
| `*` | ∗ 🞯 | ∗ 🞯 |
| `+` | 𐊛 🞢 | 𐊛 🞢 |
| `,` | ‚ ꓹ | ‚ ꓹ |
| `-` | ‐ ‑ ⁃ | ‐ ‑ |
| `.` | ․ ꓸ | ․ ꓸ |
| `/` | Ⳇ | ⁄ ∕ Ⳇ |
| `0` | ዐ 𝙾 𝟢 | 𝟶 |
| `1` | 𝟣 𝟷 | 𝟷 |
| `2` | ᒿ 𝟤 𝟸 | ᒿ 𝟤 𝟸 |
| `3` | З Ⳍ Ꝫ Ɜ 𝟥 𝟹 | З Ⳍ Ꝫ Ɜ 𝟥 𝟹 |
| `4` | Ꮞ 𝟦 𝟺 | Ꮞ 𝟦 𝟺 |
| `5` | Ƽ 𝟧 𝟻 | Ƽ 𝟧 𝟻 |
| `6` | б Ꮾ Ⳓ 𝟨 𝟼 | б Ꮾ Ⳓ 𝟨 𝟼 |
| `7` | 𝟩 𝟽 | 𝟩 𝟽 |
| `8` | 𐌚 𝟪 𝟾 | 𐌚 𝟪 𝟾 |
| `9` | Ⳋ Ꝯ 𝟫 𝟿 | Ⳋ Ꝯ 𝟫 𝟿 |
| `:` | ː ։ ∶ ꓽ ꞉ | ։ ∶ ꓽ ꞉ |
| `;` | ; ꓼ | ; ꓼ |
| `<` | ᐸ ⵦ | ⵦ |
| `=` | ꘌ | ꘌ |
| `>` | ᐳ 𖼿 𝈷 | 𖼿 𝈷 |
| `?` | Ɂ ʔ | Ɂ ʔ |
| `A` | Α А Ꭺ ꓮ 𐊠 𝖠 | Α А Ꭺ ꓮ 𐊠 𝖠 𝙰 |
| `B` | Β В Ᏼ Ⲃ ꓐ 𐊂 𐊡 𝖡 | Β В Ⲃ ꓐ 𐊂 𐊡 𝖡 𝙱 |
| `C` | Ϲ С Ꮯ ᑕ Ⅽ Ⲥ ꓚ 𐊢 𝖢 | Ϲ С Ⅽ Ⲥ ꓚ 𐊢 𐐕 𝖢 𝙲 |
| `D` | ᗞ Ⅾ ꓓ 𝖣 | 𝙳 |
| `E` | Ε Е ⴹ ꓰ 𐊆 𝖤 | Ε Е ⴹ ꓰ 𐊆 𝖤 𝙴 |
| `F` | Ϝ ᖴ ꓝ 𐊇 𝖥 | Ϝ ᖴ ꓝ 𐊇 𝖥 𝙵 |
| `G` | Ԍ Ꮐ ꓖ 𝖦 | Ԍ 𝙶 |
| `H` | Η Н ᕼ Ⲏ ꓧ 𐋏 𝖧 | Η Н ᕼ Ⲏ ꓧ 𐋏 𝖧 𝙷 |
| `I` | Ι І Ӏ ӏ ᛁ Ⲓ ⵏ ꓲ | Ι І Ӏ ⵊ Ɪ 𝙸 |
| `J` | Ϳ Ј ꓙ | Ϳ Ј Ꭻ 𝙹 |
| `K` | Κ К K Ⲕ ꓗ 𝖪 | Κ К K Ⲕ ꓗ 𝖪 𝙺 |
| `L` | ᒪ Ⅼ Ⳑ ꓡ 𐐛 𝖫 | ᒪ Ⅼ Ⳑ ꓡ 𐐛 𝖫 𝙻 |
| `M` | Μ М Ⅿ ꓟ 𝖬 | Μ Ϻ М 𝙼 |
| `N` | Ν Ⲛ ꓠ 𝖭 | Ν Ⲛ ꓠ 𝖭 𝙽 |
| `O` | Ο О Օ Ⲟ ⵔ ꓳ 𐊒 𐊫 𐐄 𐓂 𝖮 | Ο О Օ ዐ 𐐄 𝙾 |
| `P` | Ρ Р ᑭ Ⲣ ꓑ 𐊕 𝖯 | Ρ Р ᑭ Ⲣ ꓑ 𐊕 𝖯 𝙿 |
| `Q` | Ԛ 𝖰 | Ԛ 𝚀 |
| `R` | ꓣ 𝖱 | ꓣ 𝖱 𝚁 |
| `S` | Ѕ Տ Ꮪ ꓢ 𐐠 𝖲 | Ѕ Տ Ꮪ ꓢ 𐐠 𝖲 𝚂 |
| `T` | Τ Т Ⲧ ꓔ 𐊗 𐊱 𝖳 | Τ Т Ⲧ ꓔ 𐊗 𐊱 𝖳 𝚃 |
| `U` | Ս ᑌ ꓴ 𐓎 𝖴 | Ս ሀ ꓴ 𐓎 𝖴 𝚄 |
| `V` | ᐯ Ⅴ ⴸ ꓦ ꛟ 𝖵 | ᐯ Ⅴ ⴸ ꓦ ꛟ 𝖵 𝚅 |
| `W` | Ԝ Ꮃ ꓪ 𝖶 | Ԝ 𝚆 |
| `X` | Χ Х ᙭ ᚷ Ⅹ Ⲭ ⵝ ꓫ 𐊐 𐊴 𐌗 𐌢 𝖷 | Χ Х ᙭ ᚷ Ⅹ Ⲭ ⵝ ꓫ 𐊐 𐊴 𐌗 𐌢 𝖷 𝚇 |
| `Y` | Υ ϒ Ү Ⲩ ꓬ 𐊲 𝖸 | Υ ϒ Ү Ⲩ ꓬ 𐊲 𝖸 𝚈 |
| `Z` | Ζ Ꮓ ꓜ 𝖹 | Ζ ꓜ 𝖹 𝚉 |
| `[` | ⦍ ⦏ | ⦍ ⦏ |
| `\` | ∖ ⧵ 𐑘 | ⧵ 𐑘 |
| `]` | ⦎ ⦐ | ⦎ ⦐ |
| `^` | ⌃ | ⌃ |
| `_` | ⎽ | ⎽ |
| `` ` `` | ˋ ` | ˋ ` |
| `a` | а 𝖺 | а 𝖺 𝚊 |
| `b` | ᑲ ᖯ 𝖻 | 𝖻 𝚋 |
| `c` | ϲ с ᴄ ⅽ ⲥ ꮯ 𐐽 𝖼 | ϲ с ᴄ ⅽ ⲥ ꮯ 𐐽 𝖼 𝚌 |
| `d` | ԁ ᑯ ⅾ 𝖽 | ⅾ 𝖽 𝚍 |
| `e` | е 𝖾 | е 𝖾 𝚎 |
| `f` | ꬵ 𝖿 | ꬵ 𝖿 𝚏 |
| `g` | ɡ ց 𝗀 | ɡ ց 𝗀 𝚐 |
| `h` | һ 𝗁 | һ 𝗁 𝚑 |
| `i` | і ⅰ 𝗂 | і 𝚒 |
| `j` | ϳ ј 𝗃 | ϳ ј 𝚓 |
| `k` | 𝗄 | 𝗄 𝚔 |
| `l` | Ι І Ӏ ӏ ᛁ ⅼ Ⲓ ⵏ ꓲ 𝗅 | 𝚕 |
| `m` | ⅿ 𝗆 | 𝚖 |
| `n` | ո 𝗇 | ո 𝗇 𝚗 |
| `o` | ο о օ ௦ ၀ ჿ ᴏ ⲟ 𐐬 𐓪 𝗈 | ο о օ ௦ ၀ ჿ ᴏ ⲟ 𐐬 𐓪 𝗈 𝚘 |
| `p` | ρ р ⍴ 𝗉 | ρ р ⍴ 𝗉 𝚙 |
| `q` | ԛ 𝗊 | ԛ 𝗊 𝚚 |
| `r` | г ᴦ ⲅ ꭇ 𝗋 | 𝚛 |
| `s` | ѕ ꜱ ꮪ 𐑈 𝗌 | ѕ ꜱ ꮪ 𐑈 𝗌 𝚜 |
| `t` | 𝗍 | 𝗍 𝚝 |
| `u` | ʋ υ ս ᴜ 𐓶 𝗎 | υ ս ᴜ 𐓶 𝗎 𝚞 |
| `v` | ν ᴠ ⅴ ∨ ꮩ 𝗏 | ν ᴠ ⅴ ꮩ 𝗏 𝚟 |
| `w` | ԝ ᴡ ꮃ 𝗐 | ԝ ᴡ 𝚠 |
| `x` | х ⅹ ⲭ 𝗑 | х ⅹ ⲭ 𝗑 𝚡 |
| `y` | у 𝗒 | у 𝗒 𝚢 |
| `z` | ᴢ ꮓ 𝗓 | ᴢ ꮓ 𝗓 𝚣 |
| `{` |  | ❴ |
| \| | ∣ | ∣ |
| `}` |  | ❵ |
| `~` | ∼ | ∼ |

</details>
