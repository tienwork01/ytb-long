import os
import sys
from pathlib import Path


def font_path(bold=False):
    if sys.platform == 'win32':
        directory = Path(os.environ.get('SystemRoot', 'C:/Windows')) / 'Fonts'
        return directory / ('arialbd.ttf' if bold else 'arial.ttf')
    if sys.platform == 'darwin':
        directory = Path('/System/Library/Fonts/Supplemental')
        return directory / ('Arial Bold.ttf' if bold else 'Arial.ttf')
    directory = Path('/usr/share/fonts/truetype/dejavu')
    return directory / ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')
