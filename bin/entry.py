"""The Codex Driver command: one process for one CLI operation."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.realpath(__file__))), "src"))

from arbol_codex_driver.cli import entry  # noqa: E402

if __name__ == "__main__":
    entry()
