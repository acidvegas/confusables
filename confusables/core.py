#!/usr/bin/env python3
# Confusables - developed by acidvegas in python (https://git.acid.vegas/confusables)
# confusables/confusables/core.py

import random
import unicodedata

from .data import LOOSE, TERMINAL, WEB


# Variant to ASCII lookup, a few variants are shared by two characters *(0/O and I/l)*
ORIGINALS = {}
for table in (WEB, TERMINAL, LOOSE):
	for char, matches in table.items():
		for variant in matches:
			if char not in ORIGINALS.get(variant, ''):
				ORIGINALS[variant] = ORIGINALS.get(variant, '') + char


def confuse(text: str, chance: float = 1.0, terminal: bool = False, loose: bool = False) -> str:
	'''
	Replace characters with unicode variants that look the same

	:param text: The text to change
	:param chance: Odds of each character being replaced, from 0.0 to 1.0
	:param terminal: Use the variants that match in monospace fonts instead of browser fonts
	:param loose: Also use variants that read the same but do not blend in
	'''

	choices = {char: variants(char, terminal, loose) for char in set(text)}

	return ''.join(random.choice(choices[char]) if choices[char] and random.random() < chance else char for char in text)


def restore(text: str) -> str:
	'''
	Turn the variants back into plain ASCII, shared variants are guessed from the character before them

	:param text: The text to restore
	'''

	restored = ''

	for char in text:
		original = ORIGINALS.get(char, char)
		if original == '0O':
			original = '0' if restored[-1:].isdigit() else 'O'
		elif original == 'Il':
			original = 'l' if restored[-1:].islower() else 'I'
		restored += original

	return restored


def variants(char: str, terminal: bool = False, loose: bool = False) -> str:
	'''
	Get every variant of a character

	:param char: The character to look up
	:param terminal: Use the variants that match in monospace fonts, all a single column wide
	:param loose: Include variants that read the same but do not blend in
	'''

	found = (TERMINAL if terminal else WEB).get(char, '')

	if loose:
		found += ''.join(variant for variant in LOOSE.get(char, '') if not terminal or unicodedata.east_asian_width(variant) not in 'FW')

	return found
