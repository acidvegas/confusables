#!/usr/bin/env python3
# Confusables - developed by acidvegas in python (https://git.acid.vegas/confusables)
# confusables/confusables/__init__.py

__version__ = '1.0.0'
__author__  = 'acidvegas'
__email__   = 'acid.vegas@acid.vegas'
__github__  = 'https://github.com/acidvegas/confusables'
__all__     = ['LOOSE', 'TERMINAL', 'WEB', 'confuse', 'restore', 'variants']

from .core import confuse, restore, variants
from .data import LOOSE, TERMINAL, WEB
