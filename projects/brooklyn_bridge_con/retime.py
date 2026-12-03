# Remap scene/item timings in scenes.js to match actual narration word timestamps.
import re, pathlib
p = pathlib.Path(__file__).with_name('scenes.js')
src = p.read_text(encoding='utf-8')
# (old_start, old_end) -> (new_start, new_end), aligned to words.json
segs = [
    ((0.0, 6.0),   (0.0, 6.1)),     # hook
    ((6.0, 17.0),  (6.1, 12.7)),    # Parker intro
    ((17.0, 29.0), (12.7, 20.6)),   # targets
    ((29.0, 41.0), (20.6, 32.2)),   # forgery
    ((41.0, 52.0), (32.2, 40.3)),   # price
    ((52.0, 63.5), (40.3, 56.9)),   # unraveling / NYPD
    ((63.5, 73.0), (56.9, 65.0)),   # other landmarks
    ((73.0, 84.0), (65.0, 84.0)),   # legacy
]
def remap(v, is_end=False):
    for (a, b), (c, d) in segs:
        if a <= v < b or (is_end and v == b):
            return round(c + (v - a) * (d - c) / (b - a), 2)
    return v
src = re.sub(r'scene\(([\d.]+),\s*([\d.]+)', lambda m: f'scene({remap(float(m[1]))}, {remap(float(m[2]), True)}', src)
src = re.sub(r'\bt:\s*([\d.]+)', lambda m: f't: {remap(float(m[1]))}', src)
src = re.sub(r'punch\(([\d.]+)\)', lambda m: f'punch({remap(float(m[1]))})', src)
p.write_text(src, encoding='utf-8')
print(re.findall(r'scene\([^)]*\)', src))
