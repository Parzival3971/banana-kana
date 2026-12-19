"""Build the Simplified Chinese subset from NotoSansCJK-Regular.ttc (fonttools)."""
import sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTCollection

folder = Path(__file__).resolve().parents[1] / 'app/data/zh-cn'
chars = {ord(c) for path in folder.glob('*.tsv') for c in path.read_text(encoding='utf-8') if ord(c) >= 0x2000}
fonts = TTCollection(sys.argv[1], lazy=True)
font = next(f for f in fonts.fonts if f['name'].getDebugName(1) == 'Noto Sans CJK SC')
options = subset.Options()
options.layout_features = []
sub = subset.Subsetter(options=options)
sub.populate(unicodes=chars)
sub.subset(font)
font.save(folder / 'sc.otf')
