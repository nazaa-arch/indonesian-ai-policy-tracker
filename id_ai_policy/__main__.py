"""Module entry point for `python -m id_ai_policy`."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
