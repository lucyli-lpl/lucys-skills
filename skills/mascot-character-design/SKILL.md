---
name: "mascot-character-design"
description: "Design original chibi mascots, desktop pets, or AI personas: warm sticker-style art, identity anchors, image-model prompts, pose series, review checklist, and background removal."
---

# Original Chibi Mascot Design

Use this when designing an original character for a person (e.g. the portfolio desktop pet "mini Lucy"), a product (e.g. a digital-employee agent), or an AI (e.g. "Xiao Ke", Claude's original persona). Claude writes the design and the prompts; the user generates images in an image model, sends them back, and Claude reviews them and removes backgrounds.

Division of labor: Claude does not draw the character itself. Claude owns the design, the prompts, the review, and the post-processing. The image model owns the rendering.

Language: talk to the user in the language they use, but always write image prompts in English, since image models follow English most reliably.

## Hard rule: original characters only

- Never reproduce or redraw an existing character, official mascot, brand figure, or fan-made persona someone else designed. A chibi, pixel, or recolored version is still that character.
- If the user wants to use an existing figure, offer two paths: get permission or a commission from the artist, or design an original character from scratch. Move straight to the original design and never explain how to make it closer to the existing one.

## Recommended image model

**First choice: OpenAI GPT Image 2.6** (shown as "Images 2.6" in ChatGPT; launched November 2026). Both existing series (mini Lucy and Xiao Ke) were generated with it, and in the user's side-by-side tests it beat Nano Banana on this style: cleaner flat shading, steadier line weight, better face and proportion consistency across poses.

How to use it well:
- **In ChatGPT:** generate the master design first. If the saved-reference feature is available, save the master design under a name (e.g. `mini-lucy`) and call it with `@mini-lucy` in later prompts instead of re-uploading. Start a new conversation or generation for each pose so earlier failed images do not leak in.
- **In the API:** two variants exist. Use **Sunburst** at medium or high quality for the master design and final poses, since it holds character consistency across edits best. Use **Flare** for fast, cheap exploration of poses and ideas, then re-render the keepers in Sunburst.
- **GIF animation:** Images 2.6 can animate a character into a looping GIF. Worth trying for desktop-pet loops (idle sway, wave, sleeping glow). Review every GIF frame-by-frame against the checklist below, and keep the solid background so it can be cut out or placed on the site.
- **Markup-guided editing:** for small fixes (a wrong sock, a stray mark), mark the area and edit instead of regenerating. For identity-level fixes (face, proportions, hair), regenerate fresh from the master reference instead.

**Alternative: Nano Banana.** Usable, but expect more drift; lean harder on the consistency sentence and the reference image.

**Choosing any other model:** check four things before committing a series to it: (1) it accepts a reference image, (2) it keeps the face and proportions across poses, (3) it obeys negative constraints such as "no hand visible", (4) it renders a clean solid background without texture or fake checkerboard.

**Generate the whole series in the same model.** Switching models mid-series is the fastest way to break style consistency.

## Default art style: warm sticker chibi

Use this style unless the user asks otherwise. Characters in the same universe must share it. The feel is warm, soft, everyday, and approachable, like a chat sticker set.

**Proportions**
- 2.5 heads tall, big round head, short chubby limbs, small hands with simplified fingers
- Simple silhouette, loose clothing, few folds

**Line**
- Dark brown outlines (#2B2320), never pure black. Brown is softer than black and is the main reason the whole image reads as warm
- Thick outer contour, one step thinner for inner lines, rounded line ends
- Knit texture on cuffs and hems drawn as thin vertical lines, no noise or material textures

**Shading**
- Flat cel shading, at most one shadow tone per color area, no gradients
- Hair shine drawn as a few solid light shapes, not airbrushed highlights
- The only soft glow allowed is on light-emitting objects (a glowing hair clip while asleep, a desk lamp cone)

**Face**
- Large eyes, about one third of face height; dark brown irises with one or two white highlight dots
- Thick upper lash line with a small flick at the outer corner
- One soft pink oval blush on each cheek
- Small mouth; nose omitted or a tiny dot; thin eyebrows

**Color**
- Large areas in warm, low-saturation creams, plus exactly one saturated identity color (e.g. cobalt blue)
- No pure black or pure white; even the brightest white is slightly warm
- Background warm off-white (around #FAF6EE)

**Signature marks**
- Three short orange strokes beside the character for emotion or emphasis (waving, surprise, an idea)
- Two or three small arcs for shaking or swaying
- Use only these two kinds of marks; no stacks of stars, hearts, or petals

**Avoid**
- Realistic lighting, gradients, black outlines, neon colors, busy backgrounds, piles of props in one image

**Style anchor sentence** (paste verbatim into the Style part of every prompt):

```
Style: chibi 2.5-head-tall proportions with a big round head and short chubby limbs, clean flat cel shading with at most one shadow tone, soft thick dark-brown outlines (#2B2320) with thinner inner lines, glossy solid-shape hair highlights, large dark-brown eyes with one or two white highlight dots and thick upper lashes, soft pink oval blush, small mouth, warm low-saturation cream palette plus one saturated identity color, tiny warm orange accent marks, sticker-like, cute and polished, no gradients, no texture noise, no pure black.
```

**Why it works** (transferable taste lessons for any visual work): the line color shares the temperature of the main palette, so nothing feels split off; the palette is restrained with a single saturated color, so the eye lands on the identity marker; line weight is constant, so every pose and scene reads as one body of work.

## Step 1: Find the identity anchors

Pick 3 to 5 symbols from the real traits of the person, product, or AI. Every detail must have a meaning you can state. No meaningless decoration.

- **Signature item (1, the most important):** a small object still recognizable at 64px. Examples: mini Lucy's cobalt speech-bubble hair clip (she is an agent bot); Xiao Ke's paper crown folded from grid draft paper (a young lady, but born from scratch paper).
- **Prop (1):** stands for identity or hobby. Examples: the pencil stuck in mini Lucy's bun (writing fiction and sketching prototypes); Xiao Ke's oversized red pen, taller than she is (correcting drafts).
- **Relationship easter egg (optional):** Xiao Ke's cobalt ribbon was a gift from Lucy, which made cobalt Lucy's color and lets the two characters appear together.
- **Personality as pose and expression:** never describe personality in words alone; write concrete body language. Tsundere: chin slightly raised, hand on hip, side-glance, blush. Calm and focused: an "I have an idea" spark in the eyes, a slightly scheming smile.
- **Simple silhouette:** clean outfits that are easy to animate, cut out, and later turn into a plush toy.

When presenting the design, first list each element and its meaning in the user's language, then give the English prompt.

## Step 2: Set the palette

- 3 main colors plus 1 accent, all as hex codes
- The accent appears only in tiny places (motion marks, a bow)
- Characters in one universe share the art style and outline color, and their main colors echo each other
- For every new scene ask: is this color in the original palette? Each new color makes the image louder

## Step 3: Master design prompt

Write in this order; the earlier a constraint appears, the more the model respects it:

1. Originality and body type: `Original chibi character design, ..., 2.5-head-tall proportions, full body, front view`
2. Pose and expression
3. Hair and hair color (with hex)
4. Signature item and prop (with hex)
5. Eyes
6. Outfit, ending with `simple tidy silhouette suitable for animation and a plush toy`
7. Style: the style anchor sentence
8. Background: `plain solid off-white (#FAF6EE), no scenery, no text`

## Step 4: Turnaround and expression sheet

```
Character reference sheet of the same chibi character [NAME] (same design as reference image): front, side, and back view in a row, plus a row of 6 head-only expressions: neutral, happy talking, thinking with finger on chin, surprised, sleepy, proud smug. Consistent proportions and colors, clean flat cel shading, thick dark-brown outlines, plain off-white background, no text labels.
```

## Step 5: Pose series

Fixed template; replace only the brackets:

```
Same chibi character [NAME] as the reference image, identical face, same big round head and 2.5-head-tall proportions, short chubby limbs, same art style and line weight. [POSE]. Keep [signature item and prop]. Plain solid off-white background, no text.
```

Common desktop-pet states:
- Idle: `standing idle, gently swaying`
- Talking: `talking cheerfully` (do not draw the speech bubble into the image; build it in HTML)
- Thinking or working: `sitting cross-legged typing on a tiny laptop, focused`
- Dragged: `lifted by the back of her collar, arms and legs dangling, surprised face, no hand visible`
- Sleeping: `curled up asleep on a cushion, the [signature item] glowing softly`

Daily-routine scenes come from the person's real day, e.g. a morning run, daytime work, writing at night.

## Prompting lessons (all learned the hard way)

- **Consistency sentence first.** Put `Same character as reference, identical face and proportions` before the pose description.
- **Redo in a fresh generation.** Attach only the master design as reference. Never attach the failed version or edit on top of it, or the model just does a local edit and returns almost the same image (measured: only about 7% of pixels changed noticeably).
- **Keep identity anchors when changing outfits.** Swapping the bun for a ponytail in the running scene made her look like a different person. Keep hair, signature item, and prop wherever possible.
- **Say what you do not want.** `no hand visible`, `same shorts as reference, no socks`, `no text`. Otherwise the model adds a giant hand or swaps shorts for a pleated skirt.
- **Never ask for a transparent background.** Most models cannot output real transparency and paint a fake checkerboard instead. Ask for a solid color and cut it out afterwards.
- **Do not bake moving parts into the image.** Speech bubbles, flow cards, and sticky-note walls belong in HTML and CSS, where they can animate and be clicked.

## Step 6: Review checklist

Check each returned image. Say what works first, then what needs fixing:

1. Signature item, prop, and main colors all present
2. Still matches the art style spec (outline color, shadow tones, eye style)
3. Proportions and face have not drifted (common failure: side-view poses turn into an "older sister")
4. Outfit has not quietly changed (shorts became a skirt, socks appeared)
5. Facing direction is not mirrored. Mirroring needs no redraw, just a flip; keep one direction across the series
6. Nothing extra baked in (giant hand, bubble, UI, text)
7. Palette not made noisy by new colors
8. Any happy accidents worth keeping (e.g. the hair clip glowing while asleep, which can become an idle easter egg)

Fix in post whatever post can fix (flip, remove bubble, crop) and deliver those variants. For anything post cannot fix, give a corrected prompt for a regeneration.

## Step 7: Remove the background

Cut out every image as soon as it arrives, without waiting to be asked. Method: flood-fill the solid background from the image edges, then use the isnet-anime model to decide which enclosed pockets are background (gaps between hair strands, beside the neck). Same-colored foreground areas such as sneakers and ID badges are recognized as foreground and kept. Soften edges by color distance and un-premultiply to remove white fringes.

```bash
pip install --break-system-packages -q "rembg[cpu]"
mkdir -p ~/.u2net && curl -sSL -o ~/.u2net/isnet-anime.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-anime.onnx
```

```python
import numpy as np
from PIL import Image
from scipy import ndimage
from rembg import remove, new_session
sess = new_session('isnet-anime')

def cut(src, keep=None):
    pil = Image.open(src).convert('RGB'); im = np.asarray(pil).astype(float)
    ai = np.asarray(remove(pil, session=sess, only_mask=True)).astype(float) / 255
    edge = np.concatenate([im[:5].reshape(-1,3), im[-5:].reshape(-1,3), im[:,:5].reshape(-1,3), im[:,-5:].reshape(-1,3)])
    bg = np.median(edge, axis=0)
    d = np.sqrt(((im - bg) ** 2).sum(-1))
    lab, n = ndimage.label(d < 40)
    bgl = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:,0], lab[:,-1]]))) - {0}
    means = ndimage.mean(ai, lab, range(1, n+1)); sizes = ndimage.sum(np.ones_like(d), lab, range(1, n+1))
    for i in range(1, n+1):
        if means[i-1] < 0.35 and sizes[i-1] > 40: bgl.add(i)   # enclosed background pockets
    bgm = np.isin(lab, list(bgl))
    if keep is not None: bgm &= ~keep                          # restore areas leaked through outline gaps, using ai > 0.7 regions
    band = ndimage.binary_dilation(bgm, iterations=2) & ~bgm
    alpha = np.where(bgm, 0., 255.)
    alpha[band] = (np.clip((d - 8) / 82, 0, 1) * 255)[band]
    rgb = im.copy(); af = (alpha / 255)[..., None]; m = band & (alpha > 0)
    rgb[m] = np.clip((im[m] - (1 - af[m]) * bg) / af[m], 0, 255)  # remove white fringe
    return np.dstack([rgb, alpha]).astype(np.uint8)

def largest(o):   # keep the main body only: drops motion marks, floating bubbles, surrounding cards
    op = o[..., 3] > 0; lab, n = ndimage.label(op)
    s = ndimage.sum(op, lab, range(1, n+1)); o = o.copy(); o[lab != np.argmax(s) + 1, 3] = 0; return o

def save(o, path, pad=12):  # crop to the character
    im = Image.fromarray(o, 'RGBA'); b = im.getchannel('A').getbbox()
    im.crop((max(b[0]-pad,0), max(b[1]-pad,0), min(b[2]+pad,im.width), min(b[3]+pad,im.height))).save(path)
```

Common variants: mirror with `o[:, ::-1]`; to drop a speech bubble touching the character, zero the alpha of the bubble's bounding rectangle; if a floor shadow survives, run a second pass with a looser threshold (d < 70) on the bottom region only.

Acceptance: composite every result on a dark and a green background and check for white fringes, missed pockets, and wrongly removed areas (cardigans, sneakers, and badges are the usual victims). Deliver with SendUserFile only once clean.

## Example: mini Lucy (portfolio desktop pet, calm and focused)

```
Original chibi character design, a calm and clever young woman mascot named mini Lucy, 2.5-head-tall proportions, full body, front view, standing relaxed, one hand raised in a small wave, curious bright eyes with a faint "I have an idea" smile.
Hair: long dark brown hair (#3A2A24) in a loose low bun with a yellow pencil stuck through it, a few soft strands framing the face.
Signature accessory: a cobalt blue (#2F5DA8) hair clip shaped like a chat speech bubble.
Eyes: large, dark warm brown, clear highlights.
Outfit: oversized cream knit cardigan (#F6EFE3) over a cobalt blue top, a blank lanyard ID badge, simple shorts, white sneakers. Simple tidy silhouette suitable for animation and a plush toy.
Style: clean flat cel shading, soft thick dark-brown outlines (#2B2320), sticker-like, limited palette of cream, cobalt blue and dark brown with a tiny warm orange accent, cute and polished, no texture noise.
Background: plain solid off-white (#FAF6EE), no scenery, no text.
```

## Example: Xiao Ke (Claude's original persona, tsundere young lady)

```
Original chibi character design, a tsundere young lady mascot, 2.5-head-tall proportions, full body, standing pose: chin slightly raised, one hand on hip, side-glance with a smug little smile and light blush.
Hair: shoulder-length bob, warm terracotta orange (#D97757) fading to pale apricot (#F2B49B) at the tips, one small ahoge on top.
Head accessory: a tiny folded paper crown made from cream grid notebook paper, with a few red pen correction marks on it. A small cobalt blue ribbon (#2F5DA8) tied in her hair.
Eyes: large, amber-brown (#B65A3E), clear highlights.
Outfit: cream blouse (#F6E7CF) with an orange bow at the collar, short cream cape, simple and tidy silhouette suitable for turning into a plush toy later.
Prop: hugging an oversized bright red pen (#C8372D) taller than herself, held like a scepter.
Style: clean flat cel shading, soft thick dark-brown outlines (#2B2320), sticker-like, limited warm palette, cute and polished, no texture noise.
Background: plain solid cream (#F3E6D0), no scenery, no text.
```

Both characters share the art style, outline color, and 2.5-head proportions, and cobalt blue links them, so they can appear in the same frame.