import os as _o; TOOLS=_o.path.dirname(_o.path.abspath(__file__)); ROOT=_o.path.dirname(TOOLS)
import os, subprocess, math
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
BG, CARD, LEATHER, LINE = (21,16,12), (43,33,26), (74,53,38), (58,45,35)
BRASS, INK, MUTE, BRONZE = (185,153,106), (227,216,200), (184,167,148), (122,95,60)
LORA = '/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
SANS = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
SANSB = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
OUT = '/tmp/ho_work'; os.makedirs(OUT, exist_ok=True)

def serif(size, weight='SemiBold'):
    f = ImageFont.truetype(LORA, size)
    try: f.set_variation_by_name(weight)
    except Exception: pass
    return f

def base():
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    # soft vignette glow
    for i in range(40):
        a = int(6 * (1 - i/40))
        r = 900 - i*18
        d.ellipse((W/2-r, H*0.42-r, W/2+r, H*0.42+r), fill=(21+a, 16+a, 12+a))
    return im, d

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def text_block(d, text, font, color, cy, maxw=880, gap=1.18):
    lines = wrap(d, text, font, maxw)
    lh = font.size * gap
    y = cy - lh*len(lines)/2
    for ln in lines:
        d.text((W/2, y + lh/2), ln, font=font, fill=color, anchor='mm'); y += lh
    return y

def logo(d, cx, cy, r=70):
    d.ellipse((cx-r, cy-r, cx+r, cy+r), outline=BRASS, width=5)
    d.text((cx, cy+2), 'HO', font=serif(int(r*0.85), 'Bold'), fill=BRASS, anchor='mm')

def footer(d):
    d.text((W/2, H-170), 'Head Office', font=serif(44), fill=BRASS, anchor='mm')

def card(title=None, body=None, small=None, kind='plain'):
    im, d = base()
    if kind == 'cta':
        logo(d, W/2, H*0.36, 110)
        d.text((W/2, H*0.36+190), 'Head Office', font=serif(84), fill=INK, anchor='mm')
        text_block(d, body, ImageFont.truetype(SANS, 46), MUTE, H*0.36+320)
        # button
        bw, bh, by = 620, 120, H*0.68
        d.rounded_rectangle((W/2-bw/2, by-bh/2, W/2+bw/2, by+bh/2), 60, fill=BRONZE)
        d.text((W/2, by), small, font=ImageFont.truetype(SANSB, 44), fill=(237,227,213), anchor='mm')
        return im
    if title: text_block(d, title, serif(96), INK, H*0.44 if not body else H*0.38)
    if body: text_block(d, body, ImageFont.truetype(SANS, 50), MUTE, H*0.56)
    if small: d.text((W/2, H*0.30), small, font=ImageFont.truetype(SANS, 40), fill=BRASS, anchor='mm')
    footer(d)
    return im

def encode_still(im, secs, name):
    p = f'{OUT}/{name}.png'; im.save(p)
    tmp = f'{OUT}/{name}.tmp.mp4'
    fo = secs - 0.35
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',p,'-vf',
        f'format=yuv420p,loop=-1:1,trim=duration={secs},fade=t=in:st=0:d=0.35,fade=t=out:st={fo}:d=0.35',
        '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),tmp], check=True)
    os.replace(tmp, f'{OUT}/{name}.mp4'); return f'{OUT}/{name}.mp4'

def encode_frames(frames_fn, n, name):
    tmp = f'{OUT}/{name}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',tmp], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(frames_fn(i).tobytes())
    p.stdin.close(); p.wait()
    os.replace(tmp, f'{OUT}/{name}.mp4'); return f'{OUT}/{name}.mp4'

def join(parts, name):
    lst = f'{OUT}/{name}.txt'
    open(lst,'w').write(''.join(f"file '{x}'\n" for x in parts))
    tmp = f'/tmp/ho_work'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy','-movflags','+faststart',tmp], check=True)
    os.replace(tmp, f'/tmp/ho_work')

CTA_BODY = 'A private space to check in and get it off your chest.'
CTA_BTN = 'Free. Link in bio.'

# Reel 1: Things men don't say out loud
r1 = [encode_still(card(title="Things men don't say out loud"), 2.6, 'r1a')]
for i, line in enumerate(["I'm not okay.", "I'm tired of holding it all together.", "I don't know who to talk to.", "I miss who I used to be."]):
    r1.append(encode_still(card(title=f'\u201c{line}\u201d'), 2.4, f'r1b{i}'))
r1.append(encode_still(card(title='You can say it here.', body='No account. Nothing shared. Just you.'), 2.8, 'r1c'))
r1.append(encode_still(card(body=CTA_BODY, small=CTA_BTN, kind='cta'), 3.2, 'r1d'))
join(r1, 'Reel 1 Things men dont say')

# Reel 2: Heavy moment breathing
r2 = [encode_still(card(title='Head heavy right now?', body='Give me 20 seconds.'), 2.6, 'r2a')]
phases = [('Breathe in', 0.45, 1.0), ('Hold', 1.0, 1.0), ('Breathe out', 1.0, 0.45), ('Hold', 0.45, 0.45)]
PH = int(2.5*FPS)
ring_base, _ = base()
def breath_frame(i):
    k, t = divmod(i, PH); label, a, b = phases[k % 4]; f = t/PH
    s = a + (b-a)*(0.5-0.5*math.cos(math.pi*f))
    im = ring_base.copy(); d = ImageDraw.Draw(im)
    r = 330*s
    d.ellipse((W/2-r, H*0.45-r, W/2+r, H*0.45+r), fill=CARD, outline=BRASS, width=6)
    d.text((W/2, H*0.45), label, font=serif(76), fill=BRASS, anchor='mm')
    d.text((W/2, H*0.45+460), f'Round {k//4+1} of 2', font=ImageFont.truetype(SANS, 38), fill=MUTE, anchor='mm')
    footer(d)
    return im
r2.append(encode_frames(breath_frame, PH*8, 'r2b'))
r2.append(encode_still(card(title='Good. Now get it off your chest.'), 2.6, 'r2c'))
r2.append(encode_still(card(body=CTA_BODY, small=CTA_BTN, kind='cta'), 3.2, 'r2d'))
join(r2, 'Reel 2 Heavy moment')

# Reel 3: What a check in looks like
def phone_scene(step):
    im, d = base()
    x0, y0, x1, y1 = 140, 300, 940, 1560
    d.rounded_rectangle((x0, y0, x1, y1), 60, fill=(31,24,19), outline=LINE, width=4)
    d.text((x0+60, y0+90), 'Head Office', font=serif(46), fill=INK, anchor='lm')
    d.text((W/2, y0+210), 'How are you feeling today?', font=serif(50), fill=INK, anchor='mm')
    bw = 118
    for n in range(1, 11):
        row, col = divmod(n-1, 5)
        bx = x0+70 + col*(bw+22); by = y0+290 + row*(bw+22)
        on = step >= 1 and n == 6
        d.rounded_rectangle((bx, by, bx+bw, by+bw), 24, fill=BRONZE if on else LEATHER, outline=BRASS if on else LINE, width=3)
        d.text((bx+bw/2, by+bw/2), str(n), font=serif(48), fill=(237,227,213) if on else INK, anchor='mm')
    if step >= 2:
        y = y0+620
        d.rounded_rectangle((x1-560, y, x1-60, y+130), 34, fill=LEATHER)
        d.text((x1-310, y+65), "Work's doing my head in.", font=ImageFont.truetype(SANS, 36), fill=INK, anchor='mm')
    if step >= 3:
        y = y0+800
        d.rounded_rectangle((x0+60, y, x0+640, y+250), 34, fill=CARD, outline=LINE, width=3)
        d.text((x0+100, y+50), 'Skipper', font=serif(34), fill=BRASS, anchor='lm')
        yy = y+110
        for ln in ["Work can properly grind you", "down, mate. That's normal.", "Get it all out."]:
            d.text((x0+100, yy), ln, font=ImageFont.truetype(SANS, 36), fill=INK, anchor='lm'); yy += 46
    caps = ['Check in. 1 to 10.', 'Tap how you feel.', 'Get it off your chest.', 'Skipper listens.']
    d.text((W/2, 1700), caps[step], font=serif(60), fill=BRASS, anchor='mm')
    return im
r3 = [encode_still(card(title='What 30 seconds for your head looks like'), 2.6, 'r3a')]
for s in range(4): r3.append(encode_still(phone_scene(s), 2.4, f'r3b{s}'))
r3.append(encode_still(card(title='Private. On your phone.', body='No account. Nothing shared. Delete it any time.'), 2.8, 'r3c'))
r3.append(encode_still(card(body=CTA_BODY, small=CTA_BTN, kind='cta'), 3.2, 'r3d'))
join(r3, 'Reel 3 What a check in looks like')
print('done')
