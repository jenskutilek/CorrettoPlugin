from pathlib import Path
from sys import path, version_info

is_dev_mode_path = Path(__file__).parent / "dev-mode.txt"

if not is_dev_mode_path.exists():
    py_ok = False
    if version_info.major == 3:  # noqa: UP036
        if version_info.minor in (11, 12, 13, 14, 15):
            cor_path = Path(__file__).parent / f"corretto3{version_info.minor}.zip"
            if cor_path.exists():
                path.append(str(cor_path))
                py_ok = True

    if not py_ok:
        from GlyphsApp import Message

        Message(
            f"Python version {version_info.major}.{version_info.minor} "
            "is not supported by Corretto."
        )

import objc
from GlyphsApp import Glyphs
from GlyphsApp.plugins import GeneralPlugin

from corretto import Corretto


class CorrettoPlugin(GeneralPlugin):
    @objc.python_method
    def settings(self):
        self.name = Glyphs.localize({"en": "Corretto"})

    @objc.python_method
    def start(self):
        Corretto.startup()

    @objc.python_method
    def __file__(self):
        """Please leave this method unchanged"""
        return __file__
