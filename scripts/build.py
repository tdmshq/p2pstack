"""Builds the release files: one prompt for any AI, and one zip per skill."""
import pathlib, re, shutil, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
dist = root / "dist"
shutil.rmtree(dist, ignore_errors=True)
dist.mkdir()

skills = sorted((root / "skills").iterdir(), key=lambda p: (p.name != "p2p-mode", p.name))
parts = [
    "# P2P Stack\n\n"
    "You are helping a photographer with their marketing. Below are twelve skills. "
    "Follow p2p-mode in every answer. For each request, pick the one skill that fits, follow it, and ignore the rest. "
    "If the photographer hasn't been set up yet, offer studio-setup first. "
    "If you can't save files, print what you learned so they can paste it next time."
]
for skill in skills:
    _, front, body = (skill / "SKILL.md").read_text().split("---\n", 2)
    when = re.search(r"^description: (.+)$", front, re.M).group(1)
    body = re.sub(r"^# .+\n+", "", body.strip())
    body = re.sub(r"\[([^\]]+\.md)\]\(references/[^)]+\)", r"\1 (below)", body)
    parts.append(f"# {skill.name}\n\n**When:** {when}\n\n{body}")
    for ref in sorted(skill.glob("references/*.md")):
        parts.append(f"## {ref.name} (used by {skill.name})\n\n" + re.sub(r"^# .+\n+", "", ref.read_text().strip()))
    with zipfile.ZipFile(dist / f"{skill.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill.rglob("*.md")):
            z.write(f, f.relative_to(skill.parent))
parts.append("P2P Stack, by Photography to Profits. https://photographytoprofits.com")
(dist / "p2p-stack-prompt.txt").write_text("\n\n---\n\n".join(parts) + "\n")
