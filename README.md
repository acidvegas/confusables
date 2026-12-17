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

### Loose mode
By default the swaps are meant to go unnoticed. Loose mode adds 2,209 more variants that read as the same character but do not blend in: styled, circled, raised, accented, and double width letters, plus the lookalikes that were too noticeable for the strict sets.

```
𝛲aⲩ 𝑎ṫ𝐭en𝕥ⅰ𐐬n țᴏ th𝙚 ꬹⱸ𝕥𝼪eⲅ𝘀 i𝓃 ṭḩịᵴ lᵢ𝖓ẽ
```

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
confusables -L 'Hello World'            # Add the loose variants
cat notes.txt | confusables             # Read from stdin
confusables -r 'Hеllо Wоrld'            # Turn it back into plain ASCII
confusables -l                          # Show every variant
confusables -l 'abc'                    # Show the variants for a, b, and c
```

| Option             | Description                                                |
| ------------------ | ---------------------------------------------------------- |
| `-c`, `--chance`   | Odds of each character being replaced *(0 to 100)*         |
| `-l`, `--list`     | Show the variants for the given characters, or for all     |
| `-L`, `--loose`    | Also use variants that read the same but do not blend in   |
| `-r`, `--restore`  | Turn the variants back into plain ASCII                    |
| `-t`, `--terminal` | Use the variants that match in monospace fonts             |
| `-v`, `--version`  | Show the version                                           |

## Library
```python
from confusables import LOOSE, TERMINAL, WEB, confuse, restore, variants

confuse('Hello World')                 # Replace everything that has a variant
confuse('Hello World', chance=0.5)     # Give each character a 50% chance
confuse('Hello World', terminal=True)  # Use the terminal set
confuse('Hello World', loose=True)     # Add the loose variants
restore(confuse('Hello World'))        # 'Hello World'

WEB['a']                               # The web variants for a single character
variants('a', loose=True)              # Same, with the loose ones added
```

## Good to know
- `$`, `%`, `&`, and `@` only have variants in loose mode. The close matches are double the width and leave a visible gap.
- Double width variants are skipped when the terminal set is used, so columns stay lined up.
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

<details>
<summary>Show the loose table</summary>

| Character | Extra variants |
| --------- | -------------- |
| `!` | ﹗ ！ |
| `"` | ＂ |
| `#` | ﹟ ＃ |
| `$` | ֆ ﹩ ＄ |
| `%` | ﹪ ％ |
| `&` | ꝸ ﹠ ＆ 🙲 🙴 🙵 |
| `'` | ´ ʻ ʽ ʾ ˈ ˊ ΄ ՚ ՛ ՝ ᑊ ᛌ ᾽ ᾿ ῾ ‛ ′ ‵ ⳿ Ꞌ ＇ |
| `(` | ⁽ ₍ ❨ ﴾ ﹙ （ 𐅁 |
| `)` | ⁾ ₎ ❩ ﴿ ﹚ ） 𐅀 |
| `*` | ⁎ ﹡ ＊ 𐌟 |
| `+` | ᐩ ᕀ ᛭ ⁺ ₊ ﬩ ﹢ ＋ 𑁕 𖡩 |
| `,` | ¸ ⸒ ﹐ ， |
| `-` | ˗ ᝍ ‒ – − Ⲻ ⲻ ﹘ ﹣ － 𐆑 |
| `.` | ﹒ ． |
| `/` | ᜵ ╱ ⟋ ⧸ ／ 𝈺 |
| `0` | ০ ଠ ୦ ⁰ ₀ ⓪ ⓿ ０ 𝟎 𝟘 𝟬 🄋 🄌 🯰 |
| `1` | ¹ ₁ ① ❶ ➀ ➊ １ 𝟏 𝟙 𝟭 🯱 |
| `2` | ² Ƨ Ϩ Ⴧ Ჷ ₂ ② ❷ ➁ ➋ Ꙅ ꛯ Ꝛ ２ 𝟐 𝟚 𝟮 🯲 |
| `3` | ³ Ʒ Ȝ Ӡ Յ ३ ૩ ᜂ Ვ ₃ ③ ❸ ➂ ➌ Ⳅ ３ 𖼻 𝟑 𝟛 𝟯 🯳 |
| `4` | ⁴ ₄ ④ ❹ ➃ ➍ ꮞ ４ 𖺂 𝟒 𝟜 𝟰 🯴 |
| `5` | ⁵ ₅ ⑤ ❺ ➄ ➎ ５ 𑢻 𝟓 𝟝 𝟱 🯵 |
| `6` | Ϭ ⁶ ₆ ⑥ ❻ ➅ ➏ ⳓ Ⳝ ꮾ ６ 𑣕 𝟔 𝟞 𝟲 🯶 |
| `7` | ᜪ ᲄ ⁷ ₇ ⑦ ❼ ➆ ➐ ７ 𐓒 𖺊 𝟕 𝟟 𝟳 🯷 |
| `8` | Ȣ ȣ ৪ ੪ ⁸ ₈ ⑧ ❽ ➇ ➑ ꖉ ８ 𖧾 𝟖 𝟠 𝟴 🯸 |
| `9` | ৭ ੧ ୨ ⁹ ₉ ⑨ ❾ ➈ ➒ ⳋ ꝯ ９ 𝟗 𝟡 𝟵 𞋲 🯹 |
| `:` | ፡ ᎓ ᛬ ﹕ ： 𐅛 𑈺 |
| `;` | ﹔ ； |
| `<` | ˂ ᚲ ‹ ❮ ﹤ ＜ 𐌭 𖫬 |
| `=` | ᐀ ⁼ ₌ ⹀ ꓿ ꞊ ﹦ ＝ 𐆐 𑁓 |
| `>` | ˃ › ❯ ﹥ ＞ |
| `?` | ॽ ꛫ ﹖ ？ |
| `@` | ﹫ ＠ |
| `A` | À Á Â Ã Ä Å Ā Ă Ą Ǎ Ǟ Ǡ Ǻ Ȁ Ȃ Ȧ Ⱥ ᗅ ᴀ ᴬ Ḁ Ạ Ả Ấ Ầ Ẩ Ẫ Ậ Ắ Ằ Ẳ Ẵ Ặ Å Ⓐ ꭺ Ａ 𖽀 𝐀 𝐴 𝑨 𝒜 𝓐 𝔄 𝔸 𝕬 𝗔 𝘈 𝘼 𝚨 𝛢 𝜜 𝝖 𝞐 🄰 🅐 🅰 |
| `B` | Ɓ Ƃ Ƀ ʙ ᗷ ᴮ Ḃ Ḅ Ḇ ℬ Ⓑ ꕗ Ꞗ Ꞵ Ｂ 𐌁 𝐁 𝐵 𝑩 𝓑 𝔅 𝔹 𝕭 𝗕 𝘉 𝘽 𝚩 𝛣 𝜝 𝝗 𝞑 🄱 🅑 🅱 |
| `C` | Ç Ć Ĉ Ċ Č Ƈ Ȼ Ḉ ℂ ℭ ⊂ Ⓒ Ꞓ Ꞔ ꟲ Ｃ 𐌂 𐔛 𝐂 𝐶 𝑪 𝒞 𝓒 𝕮 𝗖 𝘊 𝘾 🄫 🄲 🅒 🅲 |
| `D` | Ď Đ Ɗ Ƌ ǅ ǲ Ꭰ ᗪ ᴅ ᴰ Ḋ Ḍ Ḏ Ḑ Ḓ ⅅ Ⓓ Ꟈ ꭰ Ｄ 𝐃 𝐷 𝑫 𝒟 𝓓 𝔇 𝔻 𝕯 𝗗 𝘋 𝘿 🄳 🅓 🅳 |
| `E` | È É Ê Ë Ē Ĕ Ė Ę Ě Ȅ Ȇ Ȩ Ɇ Ꭼ ᴇ ᴱ Ḕ Ḗ Ḙ Ḛ Ḝ Ẹ Ẻ Ẽ Ế Ề Ể Ễ Ệ ℰ ⋿ Ⓔ ꗋ ꭼ Ｅ 𑢦 𑢮 𝐄 𝐸 𝑬 𝓔 𝔈 𝔼 𝕰 𝗘 𝘌 𝙀 𝚬 𝛦 𝜠 𝝚 𝞔 🄴 🅔 🅴 |
| `F` | Ƒ Ḟ ℱ Ⓕ ꜰ Ꞙ ꟳ Ｆ 𐊥 𐔥 𑢢 𑣂 𝐅 𝐹 𝑭 𝓕 𝔉 𝔽 𝕱 𝗙 𝘍 𝙁 𝟊 𝟋 🄵 🅕 🅵 |
| `G` | Ĝ Ğ Ġ Ģ Ɠ Ǥ Ǧ Ǵ ɢ Ᏻ ᏻ ᴳ Ḡ Ⓖ Ꞡ ꮐ Ｇ 𝐆 𝐺 𝑮 𝒢 𝓖 𝔊 𝔾 𝕲 𝗚 𝘎 𝙂 🄶 🅖 🅶 |
| `H` | Ĥ Ħ Ȟ ʜ н Ꮋ ᴴ Ḣ Ḥ Ḧ Ḩ Ḫ ℋ ℌ ℍ Ⓗ Ⱨ Ɦ Ｈ 𝐇 𝐻 𝑯 𝓗 𝕳 𝗛 𝘏 𝙃 𝚮 𝛨 𝜢 𝝜 𝞖 🄷 🅗 🅷 |
| `I` | Ì Í Î Ï Ĩ Ī Ĭ Į İ Ɨ Ǐ Ȉ Ȋ ɪ ᴵ Ḭ Ḯ Ỉ Ị ℐ ℑ Ⅰ Ⓘ Ｉ 𝐈 𝐼 𝑰 𝓘 𝕀 𝕴 𝖨 𝗜 𝘐 𝙄 🄸 🅘 🅸 |
| `J` | Ĵ Ɉ ᒍ ᴊ ᴶ Ⓙ Ʝ ꭻ Ｊ 𝐉 𝐽 𝑱 𝒥 𝓙 𝔍 𝕁 𝕵 𝖩 𝗝 𝘑 𝙅 🄹 🅙 🅹 |
| `K` | Ķ Ƙ Ǩ Ꮶ ᛕ ᴋ ᴷ Ḱ Ḳ Ḵ Ⓚ Ⱪ Ꝁ Ꝃ Ꝅ Ꞣ Ｋ 𐔘 𝐊 𝐾 𝑲 𝒦 𝓚 𝔎 𝕂 𝕶 𝗞 𝘒 𝙆 𝚱 𝛫 𝜥 𝝟 𝞙 🄺 🅚 🅺 |
| `L` | Ĺ Ļ Ľ Ŀ Ł ǈ Ƚ ʟ Ꮮ ᴸ Ḷ Ḹ Ḻ Ḽ ℒ Ⓛ Ⱡ Ɫ ⳑ Ꝉ Ɬ ꮮ Ｌ 𐑃 𐔦 𑢣 𑢲 𖼖 𝐋 𝐿 𝑳 𝓛 𝔏 𝕃 𝕷 𝗟 𝘓 𝙇 🄻 🅛 🅻 |
| `M` | Ꮇ ᗰ ᛖ ᴍ ᴹ Ḿ Ṁ Ṃ ℳ Ⓜ Ɱ Ⲙ Ｍ 𐊰 𐌑 𝐌 𝑀 𝑴 𝓜 𝔐 𝕄 𝕸 𝗠 𝘔 𝙈 𝚳 𝛭 𝜧 𝝡 𝞛 🄼 🅜 🅼 |
| `N` | Ñ Ń Ņ Ň Ɲ ǋ Ǹ Ƞ ɴ ᴺ Ṅ Ṇ Ṉ Ṋ ℕ Ⓝ Ꞑ Ꞥ Ｎ 𐔓 𑪾 𝐍 𝑁 𝑵 𝒩 𝓝 𝔑 𝕹 𝗡 𝘕 𝙉 𝚴 𝛮 𝜨 𝝢 𝞜 🄽 🅝 🅽 |
| `O` | Ò Ó Ô Õ Ö Ø Ō Ŏ Ő Ɵ Ơ Ǒ Ǫ Ǭ Ǿ Ȍ Ȏ Ȫ Ȭ Ȯ Ȱ ౦ ೦ ഠ ဝ Ჿ ᴑ ᴼ Ṍ Ṏ Ṑ Ṓ Ọ Ỏ Ố Ồ Ổ Ỗ Ộ Ớ Ờ Ở Ỡ Ợ Ⓞ Ꝋ Ꝍ Ｏ 𐌏 𐔖 𑢵 𑣠 𖫩 𝐎 𝑂 𝑶 𝒪 𝓞 𝔒 𝕆 𝕺 𝗢 𝘖 𝙊 𝚶 𝛰 𝜪 𝝤 𝞞 𞅀 𞋰 🄾 🅞 🅾 |
| `P` | Ƥ Ꮲ ᴘ ᴩ ᴾ Ṕ Ṗ ℙ Ⓟ Ᵽ Ⳏ Ꝑ Ꝓ Ꝕ ꮲ Ｐ 𝐏 𝑃 𝑷 𝒫 𝓟 𝔓 𝕻 𝗣 𝘗 𝙋 𝚸 𝛲 𝜬 𝝦 𝞠 🄿 🅟 🅿 🆊 |
| `Q` | ℚ Ⓠ ⵕ Ꝗ Ꝙ ꞯ ꟴ Ｑ 𝐐 𝑄 𝑸 𝒬 𝓠 𝔔 𝕼 𝗤 𝘘 𝙌 🅀 🅠 🆀 |
| `R` | Ŕ Ŗ Ř Ʀ Ȑ Ȓ Ɍ ʀ Ꭱ Ꮢ ᖇ ᚱ ᴿ Ṙ Ṛ Ṝ Ṟ ℛ ℜ ℝ Ⓡ Ɽ Ꞧ ꭱ ꮢ Ｒ 𐒴 𖼵 𝐑 𝑅 𝑹 𝓡 𝕽 𝗥 𝘙 𝙍 🄬 🅁 🅡 🆁 |
| `S` | Ś Ŝ Ş Š Ș Ⴝ ჽ Ꮥ Ჽ Ṡ Ṣ Ṥ Ṧ Ṩ Ⓢ Ȿ ꕶ Ꞩ Ʂ Ꟊ Ｓ 𖫖 𖼺 𝐒 𝑆 𝑺 𝒮 𝓢 𝔖 𝕊 𝕾 𝗦 𝘚 𝙎 🅂 🅢 🆂 |
| `T` | Ţ Ť Ŧ Ƭ Ʈ Ț Ⱦ т Ꭲ ᴛ ᵀ Ṫ Ṭ Ṯ Ṱ ⊤ Ⓣ ⟙ ꔋ ꭲ Ｔ 𑢼 𖼊 𝐓 𝑇 𝑻 𝒯 𝓣 𝔗 𝕋 𝕿 𝗧 𝘛 𝙏 𝚻 𝛵 𝜯 𝝩 𝞣 🅃 🅣 🆃 |
| `U` | Ù Ú Û Ü Ũ Ū Ŭ Ů Ű Ų Ư Ǔ Ǖ Ǘ Ǚ Ǜ Ȕ Ȗ ᵁ Ṳ Ṵ Ṷ Ṹ Ṻ Ụ Ủ Ứ Ừ Ử Ữ Ự ∪ ⋃ Ⓤ Ꞹ Ｕ 𑢸 𖽂 𝐔 𝑈 𝑼 𝒰 𝓤 𝔘 𝕌 𝖀 𝗨 𝘜 𝙐 🅄 🅤 🆄 |
| `V` | Ʋ Ѵ ۷ Ꮩ Ṽ Ṿ Ⓥ ⱽ Ꝟ Ｖ 𐔝 𑢠 𖼈 𝈍 𝐕 𝑉 𝑽 𝒱 𝓥 𝔙 𝕍 𝖁 𝗩 𝘝 𝙑 𞅅 🅅 🅥 🆅 |
| `W` | Ŵ Ꮤ ᵂ Ẁ Ẃ Ẅ Ẇ Ẉ Ⓦ Ⱳ Ｗ 𑣦 𑣯 𝐖 𝑊 𝑾 𝒲 𝓦 𝔚 𝕎 𝖂 𝗪 𝘞 𝙒 🅆 🅦 🆆 |
| `X` | ᳵ Ẋ Ẍ Ⓧ ╳ Ꭓ Ｘ 𐔧 𝐗 𝑋 𝑿 𝒳 𝓧 𝔛 𝕏 𝖃 𝗫 𝘟 𝙓 𝚾 𝛸 𝜲 𝝬 𝞦 🅇 🅧 🆇 |
| `Y` | Ý Ŷ Ÿ Ƴ Ȳ Ɏ ʏ У Ꭹ Ꮍ Ẏ Ỳ Ỵ Ỷ Ỹ Ỿ Ⓨ Ｙ 𑢤 𖽃 𝐘 𝑌 𝒀 𝒴 𝓨 𝔜 𝕐 𝖄 𝗬 𝘠 𝙔 𝚼 𝛶 𝜰 𝝪 𝞤 🅈 🅨 🆈 |
| `Z` | Ź Ż Ž Ƶ Ȥ Ⴭ Ẑ Ẓ Ẕ ℤ ℨ Ⓩ Ⱬ Ɀ Ⲍ ꛉ Ᶎ Ｚ 𐔇 𑢩 𑪼 𝐙 𝑍 𝒁 𝒵 𝓩 𝖅 𝗭 𝘡 𝙕 𝚭 𝛧 𝜡 𝝛 𝞕 🅉 🅩 🆉 |
| `[` | ［ |
| `\` | ╲ ⟍ ⧹ ﹨ ＼ |
| `]` | ］ |
| `^` | ˄ ˆ ᣔ ᶺ ＾ |
| `_` | ＿ |
| `` ` `` | ｀ |
| `a` | ª à á â ã ä å ā ă ą ǎ ǟ ǡ ǻ ȁ ȃ ȧ ɑ α ᵃ ᶏ ḁ ẚ ạ ả ấ ầ ẩ ẫ ậ ắ ằ ẳ ẵ ặ ₐ ⍺ ⓐ ⱥ ꭤ ａ 𝐚 𝑎 𝒂 𝒶 𝓪 𝔞 𝕒 𝖆 𝗮 𝘢 𝙖 𝛂 𝛼 𝜶 𝝰 𝞪 |
| `b` | ƀ ƃ Ƅ ɓ Ь Ꮟ ᵇ ᵬ ᶀ ḃ ḅ ḇ ⓑ ꞗ ｂ 𐌜 𝐛 𝑏 𝒃 𝒷 𝓫 𝔟 𝕓 𝖇 𝗯 𝘣 𝙗 |
| `c` | ç ć ĉ ċ č ƈ ȼ ɕ င ᲃ ᶜ ḉ ⓒ ꞓ ꞔ ｃ 𝐜 𝑐 𝒄 𝒸 𝓬 𝔠 𝕔 𝖈 𝗰 𝘤 𝙘 𝼝 |
| `d` | ď đ ƌ ȡ ɖ ɗ Ꮷ ᵈ ᵭ ᶁ ᶑ ḋ ḍ ḏ ḑ ḓ ⅆ ⓓ ꓒ ꟈ ｄ 𐆋 𝐝 𝑑 𝒅 𝒹 𝓭 𝔡 𝕕 𝖉 𝗱 𝘥 𝙙 𝼥 |
| `e` | è é ê ë ē ĕ ė ę ě ȅ ȇ ȩ ɇ ҽ ᵉ ᶒ ḕ ḗ ḙ ḛ ḝ ẹ ẻ ẽ ế ề ể ễ ệ ₑ ℮ ℯ ⅇ ⓔ ⱸ ꬴ ｅ 𝐞 𝑒 𝒆 𝓮 𝔢 𝕖 𝖊 𝗲 𝘦 𝙚 |
| `f` | ƒ ʄ ᵮ ᶂ ᶠ ḟ ⓕ ꞙ ｆ 𝐟 𝑓 𝒇 𝒻 𝓯 𝔣 𝕗 𝖋 𝗳 𝘧 𝙛 |
| `g` | ĝ ğ ġ ģ ƍ ǥ ǧ ǵ ɠ ᵍ ᶃ ḡ ℊ ⓖ ꞡ ｇ 𝐠 𝑔 𝒈 𝓰 𝔤 𝕘 𝖌 𝗴 𝘨 𝙜 |
| `h` | ĥ ħ ȟ ɦ ʰ Һ հ Ⴙ Ꮒ ḣ ḥ ḧ ḩ ḫ ẖ ₕ ℎ ⓗ ⱨ ꞕ ｈ 𝐡 𝒉 𝒽 𝓱 𝔥 𝕙 𝖍 𝗵 𝘩 𝙝 |
| `i` | ¡ ì í î ï ĩ ī ĭ į ı ǐ ȉ ȋ ɨ ɩ ι ւ Ꭵ ᵢ ᶖ ḭ ḯ ỉ ị ⁱ ℹ ⅈ ⍳ ⓘ ⲓ ꙇ ꭵ ｉ 𑣃 𝐢 𝑖 𝒊 𝒾 𝓲 𝔦 𝕚 𝖎 𝗶 𝘪 𝙞 𝚤 𝛊 𝜄 𝜾 𝝸 𝞲 𝼚 |
| `j` | ĵ ǰ ȷ ɉ ʝ ʲ յ ⅉ ⓙ ⱼ ｊ 𝐣 𝑗 𝒋 𝒿 𝓳 𝔧 𝕛 𝖏 𝗷 𝘫 𝙟 𝚥 |
| `k` | ķ ƙ ǩ ᵏ ᶄ ḱ ḳ ḵ ₖ ⓚ ⱪ ꝁ ꝃ ꝅ ꞣ ｋ 𝐤 𝑘 𝒌 𝓀 𝓴 𝔨 𝕜 𝖐 𝗸 𝘬 𝙠 |
| `l` | ĺ ļ ľ ŀ ł ƚ ȴ ɫ ɬ ɭ ˡ ᶅ ḷ ḹ ḻ ḽ ₗ ℓ ⓛ ⱡ ꝉ ꞎ ꬷ ꬸ ꬹ ｌ 𝐥 𝑙 𝒍 𝓁 𝓵 𝔩 𝕝 𝖑 𝗹 𝘭 𝙡 𝼑 𝼓 𝼦 |
| `m` | ɱ ᵐ ᵯ ᶆ ḿ ṁ ṃ ₘ ⓜ ꬺ ｍ 𝐦 𝑚 𝒎 𝓂 𝓶 𝔪 𝕞 𝖒 𝗺 𝘮 𝙢 |
| `n` | ñ ń ņ ň ƞ ǹ ȵ ɲ ɳ ռ ᵰ ᶇ ṅ ṇ ṉ ṋ ⁿ ₙ ⓝ ꞑ ꞥ ꬻ ｎ 𝐧 𝑛 𝒏 𝓃 𝓷 𝔫 𝕟 𝖓 𝗻 𝘯 𝙣 𝼧 |
| `o` | º ò ó ô õ ö ø ō ŏ ő ơ ǒ ǫ ǭ ǿ ȍ ȏ ȫ ȭ ȯ ȱ σ ० ੦ ૦ ൦ ๐ ໐ ០ ᩅ ᪀ ᪐ ᲂ ᵒ ṍ ṏ ṑ ṓ ọ ỏ ố ồ ổ ỗ ộ ớ ờ ở ỡ ợ ₒ ℴ ⓞ ⱺ ꝋ ꝍ ｏ ﾷ 𑄤 𑓐 𝐨 𝑜 𝒐 𝓸 𝔬 𝕠 𝖔 𝗼 𝘰 𝙤 𝛐 𝛔 𝜊 𝜎 𝝄 𝝈 𝝾 𝞂 𝞸 𝞼 𝼛 |
| `p` | þ ƥ ƿ ϱ ϸ ᵖ ᵱ ᵽ ᶈ ṕ ṗ ₚ ⓟ ⲣ ⳏ ꝑ ꝓ ꝕ ｐ 𝐩 𝑝 𝒑 𝓅 𝓹 𝔭 𝕡 𝖕 𝗽 𝘱 𝙥 𝛒 𝛠 𝜌 𝜚 𝝆 𝝔 𝞀 𝞎 𝞺 𝟈 |
| `q` | ɋ ʠ գ զ ⓠ ꝗ ꝙ ｑ 𐞥 𝐪 𝑞 𝒒 𝓆 𝓺 𝔮 𝕢 𝖖 𝗾 𝘲 𝙦 |
| `r` | ŕ ŗ ř ȑ ȓ ɍ ɼ ɽ ɾ ʳ ᵣ ᵲ ᵳ ᶉ ṙ ṛ ṝ ṟ ⓡ ꞧ ꭈ ꭉ ꮁ ｒ 𝐫 𝑟 𝒓 𝓇 𝓻 𝔯 𝕣 𝖗 𝗿 𝘳 𝙧 𝼖 𝼨 |
| `s` | ś ŝ ş š ƽ ș ȿ ʂ ˢ ട ᵴ ᶊ ṡ ṣ ṥ ṧ ṩ ₛ ⓢ ꞩ ꟊ ｓ 𝐬 𝑠 𝒔 𝓈 𝓼 𝔰 𝕤 𝖘 𝘀 𝘴 𝙨 𝼞 𝼩 |
| `t` | ţ ť ŧ ƫ ƭ ț ȶ ʈ ᵗ ᵵ ṫ ṭ ṯ ṱ ẗ ₜ ⓣ ⱦ ｔ 𝐭 𝑡 𝒕 𝓉 𝓽 𝔱 𝕥 𝖙 𝘁 𝘵 𝙩 𝼉 𝼪 |
| `u` | ù ú û ü ũ ū ŭ ů ű ų ư ǔ ǖ ǘ ǚ ǜ ȕ ȗ ᵘ ᵤ ᶙ ṳ ṵ ṷ ṹ ṻ ụ ủ ứ ừ ử ữ ự ⓤ ꞟ ꞹ ꭎ ꭒ ｕ 𑣘 𝐮 𝑢 𝒖 𝓊 𝓾 𝔲 𝕦 𝖚 𝘂 𝘶 𝙪 𝛖 𝜐 𝝊 𝞄 𝞾 |
| `v` | ѵ ᵛ ᵥ ᶌ ṽ ṿ ⋁ ⓥ ⱱ ⱴ ꝟ ｖ 𑜆 𑣀 𝐯 𝑣 𝒗 𝓋 𝓿 𝔳 𝕧 𝖛 𝘃 𝘷 𝙫 𝛎 𝜈 𝝂 𝝼 𝞶 |
| `w` | ŵ ɯ ʷ ш ѡ ա ẁ ẃ ẅ ẇ ẉ ẘ ⓦ ⱳ ꟺ ꮤ ｗ 𑜊 𑜎 𑜏 𝐰 𝑤 𝒘 𝓌 𝔀 𝔴 𝕨 𝖜 𝘄 𝘸 𝙬 |
| `x` | × ˣ ᕁ ᕽ ᙮ ᝣ ᶍ ẋ ẍ ₓ ⓧ ⤫ ⤬ ⨯ ꭖ ꭗ ꭘ ꭙ ｘ 𝐱 𝑥 𝒙 𝓍 𝔁 𝔵 𝕩 𝖝 𝘅 𝘹 𝙭 |
| `y` | ý ÿ ŷ ƴ ȳ ɏ ɣ ʸ γ ү ყ ẏ ẙ ỳ ỵ ỷ ỹ ỿ ℽ ⓨ ⲩ ꭚ ｙ 𝐲 𝑦 𝒚 𝓎 𝔂 𝔶 𝕪 𝖞 𝘆 𝘺 𝙮 𝛄 𝛾 𝜸 𝝲 𝞬 |
| `z` | ź ż ž ƶ ȥ ɀ ʐ ʑ ᵶ ᶎ ᶻ ẑ ẓ ẕ ⓩ ⱬ ⲍ ⴭ ｚ 𝐳 𝑧 𝒛 𝓏 𝔃 𝔷 𝕫 𝖟 𝘇 𝘻 𝙯 |
| `{` | ﹛ ｛ |
| \| | ｜ |
| `}` | ﹜ ｝ |
| `~` | ˜ ῀ ⁓ ～ |

</details>
