# mascot-character-design

A Claude skill for designing original chibi mascots, desktop pets, and AI personas: you describe who the character is, Claude designs it and writes the image prompts, you generate the images, and Claude reviews them and cuts out the backgrounds.

![mini Lucy pose series](assets/examples/preview.png)

*mini Lucy, the desktop pet for my portfolio site. Generated with GPT Image 2.6 from the prompts in this skill; backgrounds removed with `scripts/cutout.py`.*

## What the skill covers

- **Default art style: warm sticker chibi.** 2.5-head proportions, dark-brown outlines instead of black, flat cel shading, one saturated identity color, plus a style anchor sentence to paste into every prompt
- **Identity anchors.** Turns a person's real traits into 3 to 5 meaningful symbols: one signature item, one prop, personality expressed as pose and expression
- **Prompt templates.** Master design, turnaround and expression sheet, and a pose series template for desktop-pet states and daily-routine scenes
- **Image model advice.** GPT Image 2.6 as first choice (Sunburst for final renders, Flare for exploration, GIF for idle loops), Nano Banana as an alternative
- **Prompting lessons.** Consistency sentence first, redo in a fresh generation, keep identity anchors across outfits, state what you do not want, never ask for a transparent background
- **Review checklist.** Style drift, proportion drift, outfit changes, mirrored poses, baked-in extras, noisy palettes
- **Background removal.** Edge flood fill plus the isnet-anime model, with soft edges and no white fringe

## Install

Copy `SKILL.md` into a folder named `mascot-character-design` in your skills directory (for Claude Code: `~/.claude/skills/mascot-character-design/SKILL.md`), or upload it as a skill in Claude.

## Background removal script

```bash
pip install "rembg[cpu]" scipy pillow numpy
mkdir -p ~/.u2net && curl -sSL -o ~/.u2net/isnet-anime.onnx \
  https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-anime.onnx

python scripts/cutout.py pose.png pose-cut.png            # transparent PNG, cropped to the character
python scripts/cutout.py pose.png pose-cut.png --main-only  # also drop floating marks and cards
python scripts/cutout.py pose.png pose-cut.png --flip       # mirror to match the series direction
```

Ask the image model for a plain solid background, not a transparent one, then run the script.

## Originals only

The skill only designs original characters. It will not reproduce or redraw existing characters, official mascots, brand figures, or fan-made personas.

## License

The skill text and script are MIT licensed. The mini Lucy character and images in `assets/examples/` are my personal character: please do not reuse them as your own mascot.
