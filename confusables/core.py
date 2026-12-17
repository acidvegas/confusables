#!/usr/bin/env python3
# Confusables - developed by acidvegas in python (https://git.acid.vegas/confusables)
# confusables/confusables/core.py

import random

from .data import TERMINAL, WEB


# Variant to ASCII lookup, a few variants are shared by two characters *(0/O and I/l)*
ORIGINALS = {}
for table in (WEB, TERMINAL):
	for char, variants in table.items():
		for variant in variants:
			if char not in ORIGINALS.get(variant, ''):
				ORIGINALS[variant] = ORIGINALS.get(variant, '') + char


def confuse(text: str, chance: float = 1.0, terminal: bool = False) -> str:
	'''
	Replace characters with unicode variants that look the same

	:param text: The text to change
	:param chance: Odds of each character being replaced, from 0.0 to 1.0
	:param terminal: Use the variants that match in monospace fonts instead of browser fonts
	'''

	table = TERMINAL if terminal else WEB

	return ''.join(random.choice(table[char]) if char in table and random.random() < chance else char for char in text)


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
