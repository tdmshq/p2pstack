"""Turns the frames from render.cjs into GIFs and shrinks the stills."""
import json, pathlib
from PIL import Image

art = pathlib.Path(__file__).resolve().parent
images = art.parent / "images"
for name, colors, last in (("audit", 64, 6000), ("ghost", 48, 20000)):
    frames = json.loads((art / "frames" / name / "list.json").read_text())
    frames[-1][1] = last  # long enough to read the final frame
    shots = [Image.open(art / "frames" / name / f).convert("RGB") for f, _ in frames]
    picks = [shots[i] for i in sorted({0, len(shots) // 3, len(shots) // 2, 2 * len(shots) // 3, len(shots) - 1})]
    strip = Image.new("RGB", (shots[0].width, shots[0].height * len(picks)))
    for i, shot in enumerate(picks):
        strip.paste(shot, (0, i * shot.height))
    palette = strip.quantize(colors, method=Image.Quantize.MEDIANCUT, dither=0)
    out = [s.quantize(palette=palette, dither=0) for s in shots]
    out[0].save(images / f"{name}.gif", save_all=True, append_images=out[1:], duration=[d for _, d in frames], loop=0, optimize=True, disposal=1)
for still in [*images.glob("*.png"), art.parent.parent / ".claude-plugin/icon.png"]:
    colors = {"banner": 128, "icon": 32}.get(still.stem, 24)
    Image.open(still).convert("RGB").quantize(colors, method=Image.Quantize.MEDIANCUT, dither=0).save(still, optimize=True)
