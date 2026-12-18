import os as _o; TOOLS=_o.path.dirname(_o.path.abspath(__file__)); ROOT=_o.path.dirname(TOOLS)
src = open(TOOLS+'/base_reels.py').read().split('CTA_BODY =')[0]
exec(src)
from PIL import ImageFont, ImageDraw

CTA_BODY = 'A private space to check in and get it off your chest.'
CTA_BTN = 'Free. Link in bio.'
S = lambda n: ImageFont.truetype(SANS, n)
SB = lambda n: ImageFont.truetype(SANSB, n)
X0, Y0, X1, Y1 = 170, 260, 910, 1560  # phone screen

def phone(caption, sub=None):
    im, d = base()
    d.rounded_rectangle((X0-22, Y0-22, X1+22, Y1+22), 80, fill=(10,8,6), outline=LINE, width=4)
    d.rounded_rectangle((X0, Y0, X1, Y1), 60, fill=(31,24,19))
    d.rounded_rectangle((W/2-90, Y0+18, W/2+90, Y0+52), 17, fill=(10,8,6))
    d.text((W/2, 1680), caption, font=serif(62), fill=BRASS, anchor='mm')
    if sub: d.text((W/2, 1760), sub, font=S(36), fill=MUTE, anchor='mm')
    return im, d

def ring(d, box, pad=14):
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0-pad, y0-pad, x1+pad, y1+pad), 28, outline=BRASS, width=7)

def ho_icon(d, x, y, s):
    d.rounded_rectangle((x, y, x+s, y+s), int(s*0.22), fill=(31,24,19), outline=LINE, width=2)
    r = s*0.36
    d.ellipse((x+s/2-r, y+s/2-r, x+s/2+r, y+s/2+r), outline=BRASS, width=max(3, int(s/30)))
    d.text((x+s/2, y+s/2+2), 'HO', font=serif(int(s*0.3), 'Bold'), fill=BRASS, anchor='mm')

def share_icon(d, cx, cy, s=26, col=INK):
    d.rectangle((cx-s, cy-s*0.3, cx+s, cy+s*1.1), outline=col, width=4)
    d.rectangle((cx-s*0.45, cy-s*0.35, cx+s*0.45, cy-s*0.25), fill=(31,24,19))
    d.line((cx, cy-s*1.2, cx, cy+s*0.5), fill=col, width=4)
    d.line((cx-s*0.5, cy-s*0.7, cx, cy-s*1.2), fill=col, width=4)
    d.line((cx+s*0.5, cy-s*0.7, cx, cy-s*1.2), fill=col, width=4)

def s_profile():
    im, d = phone('1. Tap the link in our bio')
    ho_icon(d, X0+50, Y0+120, 160)
    d.text((X0+250, Y0+165), 'headoffice.app', font=SB(40), fill=INK, anchor='lm')
    d.text((X0+250, Y0+225), 'Head Office', font=S(34), fill=MUTE, anchor='lm')
    y = Y0+340
    for ln in ['A private space for men to check in', 'and get it off your chest.', 'No account. Nothing shared. Just you.']:
        d.text((X0+50, y), ln, font=S(32), fill=INK, anchor='lm'); y += 46
    d.text((X0+50, y+20), 'head-office.netlify.app', font=SB(34), fill=(160,190,230), anchor='lm')
    ring(d, (X0+40, y-5, X0+440, y+45))
    for i in range(3):
        for j in range(3):
            bx = X0+20+j*235; by = Y0+680+i*200
            d.rectangle((bx, by, bx+225, by+190), fill=CARD)
    return im

def s_menu():
    im, d = phone('2. Tap \u2022\u2022\u2022 then Open in browser')
    d.line((X0+60, Y0+92, X0+96, Y0+128), fill=INK, width=4); d.line((X0+96, Y0+92, X0+60, Y0+128), fill=INK, width=4)
    d.text((W/2, Y0+110), 'head-office.netlify.app', font=S(30), fill=MUTE, anchor='mm')
    d.text((X1-60, Y0+105), '\u2022\u2022\u2022', font=SB(40), fill=INK, anchor='rm')
    ring(d, (X1-130, Y0+80, X1-50, Y0+130), 10)
    d.rectangle((X0, Y0+170, X1, Y1-60), fill=BG)
    ho_icon(d, W/2-80, Y0+360, 160)
    d.text((W/2, Y0+600), 'Head Office', font=serif(56), fill=INK, anchor='mm')
    sy = Y1-460
    d.rounded_rectangle((X0+20, sy, X1-20, Y1-40), 40, fill=CARD, outline=LINE, width=2)
    items = ['Copy link', 'Open in browser', 'Share via']
    for k, it in enumerate(items):
        yy = sy+90+k*120
        d.text((X0+80, yy), it, font=S(40), fill=INK, anchor='lm')
        if k == 1: ring(d, (X0+50, yy-45, X1-50, yy+45), 6)
    return im

def s_safari():
    im, d = phone('3. Tap the Share button', 'On newer iPhones it sits under \u2022\u2022\u2022')
    d.rectangle((X0, Y0+80, X1, Y1-200), fill=BG)
    ho_icon(d, W/2-80, Y0+300, 160)
    d.text((W/2, Y0+540), 'Head Office', font=serif(56), fill=INK, anchor='mm')
    d.text((W/2, Y0+620), 'How are you feeling today?', font=S(34), fill=MUTE, anchor='mm')
    d.rounded_rectangle((X0+40, Y1-180, X1-40, Y1-110), 35, fill=CARD)
    d.text((W/2, Y1-145), 'head-office.netlify.app', font=S(30), fill=INK, anchor='mm')
    by = Y1-55
    for k, cx in enumerate([X0+90, X0+230, W/2, X1-230, X1-90]):
        if k == 2:
            share_icon(d, cx, by, 20); ring(d, (cx-40, by-45, cx+40, by+40), 8)
        else:
            d.ellipse((cx-8, by-8, cx+8, by+8), fill=MUTE)
    return im

def s_sheet():
    im, d = phone('4. Tap Add to Home Screen', 'Scroll down the list if you cannot see it')
    d.rectangle((X0, Y0+80, X1, Y0+400), fill=BG)
    sy = Y0+330
    d.rounded_rectangle((X0+10, sy, X1-10, Y1-10), 50, fill=CARD)
    ho_icon(d, X0+50, sy+50, 110)
    d.text((X0+190, sy+90), 'Head Office', font=SB(38), fill=INK, anchor='lm')
    d.text((X0+190, sy+135), 'head-office.netlify.app', font=S(30), fill=MUTE, anchor='lm')
    items = ['Copy', 'Add to Reading List', 'Add Bookmark', 'Add to Favourites', 'Add to Home Screen', 'Find on Page']
    for k, it in enumerate(items):
        yy = sy+260+k*115
        d.rounded_rectangle((X0+40, yy-48, X1-40, yy+48), 20, fill=LEATHER)
        d.text((X0+80, yy), it, font=S(38), fill=INK, anchor='lm')
        if k == 4: ring(d, (X0+40, yy-48, X1-40, yy+48), 8)
    return im

def s_add():
    im, d = phone('5. Tap Add')
    d.text((X0+60, Y0+110), 'Cancel', font=S(36), fill=(160,190,230), anchor='lm')
    d.text((W/2, Y0+110), 'Add to Home Screen', font=SB(36), fill=INK, anchor='mm')
    d.text((X1-60, Y0+110), 'Add', font=SB(38), fill=(160,190,230), anchor='rm')
    ring(d, (X1-145, Y0+80, X1-50, Y0+140), 8)
    d.rounded_rectangle((X0+40, Y0+190, X1-40, Y0+420), 30, fill=CARD)
    ho_icon(d, X0+70, Y0+215, 180)
    d.text((X0+290, Y0+270), 'Head Office', font=S(40), fill=INK, anchor='lm')
    d.line((X0+290, Y0+310, X1-70, Y0+310), fill=LINE, width=2)
    d.text((X0+290, Y0+360), 'head-office.netlify.app', font=S(28), fill=MUTE, anchor='lm')
    return im

def s_home():
    im, d = phone("Done. It's on your home screen.")
    s, g = 130, 48
    gx = X0 + (X1-X0 - (4*s+3*g))/2
    for i in range(5):
        for j in range(4):
            x = gx + j*(s+g); y = Y0+130 + i*(s+90)
            if (i, j) == (2, 1):
                ho_icon(d, x, y, s); ring(d, (x, y, x+s, y+s), 12)
                d.text((x+s/2, y+s+32), 'Head Office', font=S(26), fill=INK, anchor='mm')
            else:
                d.rounded_rectangle((x, y, x+s, y+s), 30, fill=LEATHER)
    return im

parts = [encode_still(card(title='Save Head Office to your phone', body='Like an app. Takes 20 seconds.'), 2.8, 'r4a')]
for k, fn in enumerate([s_profile, s_menu, s_safari, s_sheet, s_add, s_home]):
    parts.append(encode_still(fn(), 3.0, f'r4b{k}'))
parts.append(encode_still(card(title='On Android?', body='Open the link in Chrome, tap the three dots, then Add to Home screen.'), 3.2, 'r4c'))
parts.append(encode_still(card(body=CTA_BODY, small=CTA_BTN, kind='cta'), 3.2, 'r4d'))
join(parts, 'Reel 4 Save it to your phone')
print('done')
