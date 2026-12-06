# Makes the player figures (dolls/<espnId>.webp): a drawn body in the team's
# main (Icon) uniform colours, trim, wordmark and the player's own number,
# with the player's ESPN headshot on top.
# Inputs: body.png (Canva body on green), heads/<id>.png (ESPN), data/skin.json,
# data/jersey.json ({id: [number, teamAbbr]}).
# Run: python3 tools/make_dolls.py BODY.png HEADS_DIR [ids...]
import json, os, sys, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent.parent
BODY, HEADS = sys.argv[1], sys.argv[2]
ONLY = set(sys.argv[3:])

# team: base, letters, outline, trim, wordmark, style ('sans' | 'serif' | 'italic')
UNI = {
 'ATL': ('#C8102E', '#FFFFFF', '#000000', '#FFFFFF', 'HAWKS', 'sans'),
 'BOS': ('#007A33', '#FFFFFF', '#000000', '#FFFFFF', 'CELTICS', 'serif'),
 'BKN': ('#111111', '#FFFFFF', '#111111', '#FFFFFF', 'BROOKLYN', 'sans'),
 'CHA': ('#00788C', '#FFFFFF', '#1D1160', '#1D1160', 'HORNETS', 'sans'),
 'CHI': ('#CE1141', '#FFFFFF', '#000000', '#000000', 'BULLS', 'sans'),
 'CLE': ('#860038', '#FDBB30', '#041E42', '#FDBB30', 'CAVALIERS', 'sans'),
 'DAL': ('#00538C', '#FFFFFF', '#B8C4CA', '#B8C4CA', 'DALLAS', 'sans'),
 'DEN': ('#0E2240', '#FEC524', '#8B2131', '#FEC524', 'DENVER', 'sans'),
 'DET': ('#1D42BA', '#FFFFFF', '#C8102E', '#C8102E', 'DETROIT', 'sans'),
 'GS':  ('#1D428A', '#FFC72C', '#1D428A', '#FFC72C', 'GOLDEN STATE', 'sans'),
 'HOU': ('#CE1141', '#FFFFFF', '#000000', '#000000', 'ROCKETS', 'sans'),
 'IND': ('#002D62', '#FDBB30', '#002D62', '#FDBB30', 'PACERS', 'sans'),
 'LAC': ('#1D428A', '#FFFFFF', '#C8102E', '#C8102E', 'CLIPPERS', 'sans'),
 'LAL': ('#FDB927', '#552583', '#FFFFFF', '#552583', 'LAKERS', 'italic'),
 'MEM': ('#12173F', '#5D76A9', '#F5B112', '#5D76A9', 'GRIZZLIES', 'sans'),
 'MIA': ('#111111', '#FFFFFF', '#98002E', '#98002E', 'HEAT', 'sans'),
 'MIL': ('#00471B', '#EEE1C6', '#0077C0', '#EEE1C6', 'BUCKS', 'sans'),
 'MIN': ('#0C2340', '#FFFFFF', '#78BE20', '#78BE20', 'MINNESOTA', 'sans'),
 'NO':  ('#0C2340', '#FFFFFF', '#C8A05B', '#C8A05B', 'PELICANS', 'sans'),
 'NY':  ('#006BB6', '#FFFFFF', '#F58426', '#F58426', 'NEW YORK', 'sans'),
 'OKC': ('#007AC1', '#FFFFFF', '#EF3B24', '#EF3B24', 'THUNDER', 'sans'),
 'ORL': ('#0077C0', '#FFFFFF', '#000000', '#000000', 'MAGIC', 'sans'),
 'PHI': ('#006BB6', '#FFFFFF', '#ED174C', '#ED174C', 'PHILA', 'serif'),
 'PHX': ('#1D1160', '#FFFFFF', '#E56020', '#E56020', 'SUNS', 'sans'),
 'POR': ('#111111', '#FFFFFF', '#E03A3E', '#E03A3E', 'PORTLAND', 'sans'),
 'SAC': ('#5A2D81', '#FFFFFF', '#000000', '#63727A', 'KINGS', 'sans'),
 'SA':  ('#111111', '#FFFFFF', '#C4CED4', '#C4CED4', 'SPURS', 'sans'),
 'TOR': ('#CE1141', '#FFFFFF', '#000000', '#000000', 'RAPTORS', 'sans'),
 'UTAH': ('#3E2680', '#FFFFFF', '#000000', '#000000', 'JAZZ', 'sans'),
 'WSH': ('#002B5C', '#FFFFFF', '#E31837', '#E31837', 'WIZARDS', 'sans'),
}
FONTS = {'sans': '/usr/share/fonts/opentype/inter/Inter-Black.otf',
         'italic': '/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',
         'serif': '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'}
NUMFONT = '/usr/share/fonts/opentype/inter/Inter-Black.otf'

hx = lambda h: np.array([int(h.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)], np.float32)
B = np.asarray(Image.open(BODY).convert('RGB')).astype(np.float32)
H, W, _ = B.shape
r, g, b = B[..., 0], B[..., 1], B[..., 2]
bg = (g > r + 28) & (g > b + 22)
alpha = np.where(bg, 0, 255).astype(np.uint8)
alpha = np.asarray(Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)))
NECK, WAIST = 690, 1100
mx = B.max(2); mn = B.min(2); sat = (mx - mn) / (mx + 1)
yy = np.arange(H)[:, None] * np.ones((1, W))
cloth = (sat < 0.12) & (mx > 120) & (yy > NECK - 20) & (yy < 1420) & (~bg)
skin = (r > g * 1.1) & (g > b * 1.05) & (~bg) & (yy > NECK - 30) & (mx > 40)
bodyskin = B[skin].mean(axis=0)
L = (0.3 * r + 0.59 * g + 0.11 * b) / 235.0
# trim: cloth next to skin (collar, armholes, shorts hem), shorts side stripes, waistband
near = np.asarray(Image.fromarray((skin * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(25))) > 0
trim = cloth & near
side = np.zeros_like(cloth)
for y in range(WAIST + 20, 1400):
    xs = np.where(cloth[y])[0]
    if len(xs) > 40:
        side[y, xs.min():xs.min() + 22] = True; side[y, xs.max() - 21:xs.max() + 1] = True
trim |= side & cloth
trim |= cloth & (yy >= WAIST) & (yy < WAIST + 26)

SK = json.loads((HERE / 'data' / 'skin.json').read_text())
JN = json.loads((HERE / 'data' / 'jersey.json').read_text()) if (HERE / 'data' / 'jersey.json').exists() else {}

def head(pid):
    im = Image.open(f'{HEADS}/{pid}.png').convert('RGBA'); w, h = im.size
    A = np.asarray(im)[..., 3]
    rows = np.where((A > 128).any(axis=1))[0]; y0 = rows[0]
    ey = int(h * 0.36); rr = np.where(A[ey] > 128)[0]; cx = (rr[0] + rr[-1]) / 2 if len(rr) else w / 2
    chin = int(h * 0.655); bot = int(h * 0.72); half = int(h * 0.42)
    c = im.crop((int(cx - half), max(0, y0 - 2), int(cx + half), bot))
    a = np.asarray(c).astype(np.float32).copy(); hh, ww = a.shape[:2]
    X = np.abs(np.arange(ww)[None, :] - ww / 2); Y = np.arange(hh)[:, None] + max(0, y0 - 2)
    cy = h * 0.38; rx = h * 0.27; ry = chin - cy
    e = np.sqrt((X / rx) ** 2 + (np.maximum(Y - cy, 0) / ry) ** 2)
    m = np.where(Y < cy, 1.0, np.clip((1 - e) * 14, 0, 1))
    m = np.maximum(m, np.clip((h * 0.075 - X) / 5, 0, 1) * (Y > h * 0.55))
    a[..., 3] *= m * np.clip((bot - Y) / (h * 0.05), 0, 1)
    return Image.fromarray(a.astype(np.uint8)), h

def fit_font(path, text, maxw, size):
    while size > 20:
        f = ImageFont.truetype(path, size)
        if f.getlength(text) <= maxw: return f
        size -= 4
    return ImageFont.truetype(path, size)

def make(pid, team):
    base, ink, edge, tr, word, style = UNI.get(team, ('#444444', '#FFFFFF', '#000000', '#FFFFFF', team, 'sans'))
    out = B.copy()
    col = np.clip(hx(base)[None, None, :] * np.clip(L, 0.25, 1.15)[..., None] * 1.08 + np.clip(L - 0.95, 0, 1)[..., None] * 120, 0, 255)
    out[cloth] = col[cloth]
    tcol = np.clip(hx(tr)[None, None, :] * np.clip(L, 0.45, 1.1)[..., None] * 1.05, 0, 255)
    out[trim] = tcol[trim]
    if pid in SK:
        ps = hx(SK[pid]); lum = lambda a: 0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2]
        k = (lum(B[skin]) / lum(bodyskin))[:, None]
        out[skin] = np.clip(ps[None, :] * np.minimum(k, 1.25) + np.clip(k - 1.25, 0, 3) * 40, 0, 255)
    img = Image.fromarray(out.astype(np.uint8)).convert('RGBA'); img.putalpha(Image.fromarray(alpha))
    d = np.asarray(img).copy(); d[:NECK - 8, :, 3] = 0; img = Image.fromarray(d)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    f = fit_font(FONTS[style], word, 225 if len(word) > 8 else 210, 58)
    dr.text((545, 850), word, font=f, fill=ink, anchor='mm', stroke_width=4, stroke_fill=edge)
    num = (JN.get(pid) or [''])[0]
    if num:
        nf = ImageFont.truetype(NUMFONT, 150 if len(num) < 2 else 132)
        dr.text((545, 975), num, font=nf, fill=ink, anchor='mm', stroke_width=6, stroke_fill=edge)
    la = np.asarray(lay).astype(np.float32)
    la[..., :3] *= np.clip(L, 0.55, 1.05)[..., None]
    la[..., 3] *= cloth
    img.alpha_composite(Image.fromarray(la.clip(0, 255).astype(np.uint8)))
    hd, hwid = head(pid); s = 1060 / hwid
    hd = hd.resize((int(hd.width * s), int(hd.height * s)), Image.LANCZOS)
    img.alpha_composite(hd, (int(540 - hd.width / 2), int(NECK + 30 - hd.height)))
    return img.crop((49, 0, 49 + 982, 1920)).resize((330, 645), Image.LANCZOS)

if __name__ == '__main__':
    inj = json.loads((HERE / 'data' / 'injuries.json').read_text())
    hist = json.loads((HERE / 'data' / 'history.json').read_text())
    team = {pid: v[1] for pid, v in hist['players'].items()}
    team.update({pid: v[1] for pid, v in JN.items() if v[1]})  # ESPN's current team, so the number matches
    team.update({p['id']: p['team'] for p in inj['players']})  # today's injury report wins
    n = 0
    for pid, tm in team.items():
        if ONLY and pid not in ONLY: continue
        if not os.path.exists(f'{HEADS}/{pid}.png') or pid not in SK: continue
        make(pid, tm).save(HERE / 'dolls' / f'{pid}.webp', 'WEBP', quality=82, method=6); n += 1
    print('made', n)
