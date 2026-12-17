#!/usr/bin/env python3
# Confusables - developed by acidvegas in python (https://git.acid.vegas/confusables)
# confusables/confusables/__main__.py

import argparse
import sys

from . import __version__
from .core import confuse, restore, variants
from .data import LOOSE, TERMINAL, WEB


def chance_type(value: str) -> float:
	'''
	Parse a replacement chance

	:param value: A number from 0 to 100
	'''

	number = float(value)

	if not 0 <= number <= 100:
		raise argparse.ArgumentTypeError('must be from 0 to 100')

	return number / 100


def cli_entry():
	'''Run the command line tool'''

	parser = argparse.ArgumentParser(prog='confusables', description='Swap characters with unicode variants that look the same')
	parser.add_argument('text', nargs='*', help='text to change (reads stdin when empty)')
	parser.add_argument('-c', '--chance', type=chance_type, default=1.0, metavar='PERCENT', help='odds of each character being replaced (default: 100)')
	parser.add_argument('-L', '--loose', action='store_true', help='also use variants that read the same but do not blend in')
	parser.add_argument('-t', '--terminal', action='store_true', help='use the variants that match in monospace fonts')
	parser.add_argument('-v', '--version', action='version', version=f'%(prog)s {__version__}')
	mode = parser.add_mutually_exclusive_group()
	mode.add_argument('-l', '--list', nargs='?', const='', metavar='CHARS', help='show the variants for CHARS, or for everything')
	mode.add_argument('-r', '--restore', action='store_true', help='turn the variants back into plain ASCII')
	args = parser.parse_args()

	if args.list is not None:
		show_table(args.list, args.terminal, args.loose)
		return

	for line in [' '.join(args.text) + '\n'] if args.text else sys.stdin:
		sys.stdout.write(restore(line) if args.restore else confuse(line, args.chance, args.terminal, args.loose))


def show_table(chars: str, terminal: bool, loose: bool):
	'''
	Print the variants of each character with their codepoints

	:param chars: Characters to show, everything when empty
	:param terminal: Show the terminal set instead of the web set
	:param loose: Include the loose variants
	'''

	for char in chars or sorted({*WEB, *TERMINAL, *LOOSE}):
		print(char, ' '.join(f'{variant} U+{ord(variant):04X}' for variant in variants(char, terminal, loose)) or 'no variants', sep='  ')



if __name__ == '__main__':
	cli_entry()
