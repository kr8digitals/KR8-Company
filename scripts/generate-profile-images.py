from PIL import Image
import os

SRC='public/img'
OUT='public/img/profile'
os.makedirs(OUT, exist_ok=True)

def cover(src, dst, w, h, focus_y=0.5, quality=88, fmt=None):
    im = Image.open(os.path.join(SRC, src)).convert('RGB')
    sw, sh = im.size
    target = w / h
    if sw / sh > target:            # too wide -> crop width
        nw, nh = int(sh * target), sh
    else:                            # too tall -> crop height
        nw, nh = sw, int(sw / target)
    x = (sw - nw) // 2
    y = int((sh - nh) * focus_y)
    im = im.crop((x, y, x + nw, y + nh)).resize((w, h), Image.LANCZOS)
    im.save(os.path.join(OUT, dst), quality=quality, optimize=True, progressive=True)

def logo(bg, dst, size=1024, pad=0.14):
    src = Image.open(f'{SRC}/brand/kr8-mark.png').convert('RGBA')
    canvas = Image.new('RGB', (size, size), bg)
    inner = int(size * (1 - 2 * pad))
    src = src.resize((inner, inner), Image.LANCZOS)
    canvas.paste(src, ((size - inner) // 2, (size - inner) // 2), src)
    canvas.save(os.path.join(OUT, dst), optimize=True)

# 1-2  Logo / avatar marks
logo('#f6f2fb', 'kr8-logo-1024.png')
logo('#0a0614', 'kr8-logo-dark-1024.png')

# 3  Founder portrait, square
cover('team/founder-timfire.jpg', 'kr8-founder-1024.jpg', 1024, 1024, focus_y=0.35)

# 4  Wide 3:1 cover
cover('hero/daylight-studio-arch.webp', 'kr8-cover-1500x500.jpg', 1500, 500, focus_y=0.42)

# 5  Standard 1.91:1 cover
cover('hero/daylight-prism-atelier.webp', 'kr8-cover-1200x630.jpg', 1200, 630, focus_y=0.45)

# 6  Academy
cover('cinema/academy-cohort-cinema-desk.webp', 'kr8-academy-1200x630.jpg', 1200, 630, focus_y=0.45)

# 7  Team / live training
cover('programs/free-training-academy.webp', 'kr8-team-1200x630.jpg', 1200, 630, focus_y=0.42)

# 8  Client work
cover('sites/afristem-full.webp', 'kr8-work-afristem-1200x630.jpg', 1200, 630, focus_y=0.40)

# 9  Brand / design craft
cover('services/brand-identity.webp', 'kr8-brand-identity-1200x630.jpg', 1200, 630, focus_y=0.45)

# 10 Studio
cover('about/kr8-ecosystem-studio.webp', 'kr8-studio-1200x630.jpg', 1200, 630, focus_y=0.42)

# square variants for gallery crops
cover('cinema/academy-cohort-cinema-desk.webp', 'kr8-academy-1024-square.jpg', 1024, 1024, focus_y=0.35)
cover('programs/free-training-academy.webp',   'kr8-team-1024-square.jpg',    1024, 1024, focus_y=0.38)
cover('about/kr8-ecosystem-studio.webp',       'kr8-studio-1024-square.jpg',  1024, 1024, focus_y=0.42)
cover('services/brand-identity.webp',          'kr8-brand-1024-square.jpg',   1024, 1024, focus_y=0.45)
cover('cinema/website-engineering-cinema-desk.webp','kr8-services-web-1200x630.jpg',1200,630,focus_y=0.45)

for f in sorted(os.listdir(OUT)):
    p = os.path.join(OUT, f)
    im = Image.open(p)
    print(f'{im.size[0]:>5}x{im.size[1]:<5} {os.path.getsize(p)/1024:7.1f} KB  {f}')
