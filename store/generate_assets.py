#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import os

STORE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_font(size):
    """Try to get a good font, fallback to default."""
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/ubuntu/Ubuntu-Bold.ttf",
    ]
    for fp in font_paths:
        if os.path.exists(fp):
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()

def draw_rounded_rect(draw, xy, radius, fill):
    x0, y0, x1, y1 = xy
    draw.rectangle([x0+radius, y0, x1-radius, y1], fill=fill)
    draw.rectangle([x0, y0+radius, x1, y1-radius], fill=fill)
    draw.pieslice([x0, y0, x0+2*radius, y0+2*radius], 180, 270, fill=fill)
    draw.pieslice([x1-2*radius, y0, x1, y0+2*radius], 270, 360, fill=fill)
    draw.pieslice([x0, y1-2*radius, x0+2*radius, y1], 90, 180, fill=fill)
    draw.pieslice([x1-2*radius, y1-2*radius, x1, y1], 0, 90, fill=fill)

def gradient_bg(img, color1, color2):
    draw = ImageDraw.Draw(img)
    w, h = img.size
    for y in range(h):
        r = int(color1[0] + (color2[0]-color1[0])*y/h)
        g = int(color1[1] + (color2[1]-color1[1])*y/h)
        b = int(color1[2] + (color2[2]-color1[2])*y/h)
        draw.line([(0,y),(w,y)], fill=(r,g,b))

# ===== 1. ICON 512x512 =====
def make_icon():
    img = Image.new('RGB', (512, 512))
    gradient_bg(img, (255, 140, 0), (255, 60, 80))  # orange to red
    draw = ImageDraw.Draw(img)
    # Rounded square background
    draw_rounded_rect(draw, (30, 30, 482, 482), 60, (50, 40, 30))
    # Inner rounded rect
    draw_rounded_rect(draw, (50, 50, 462, 462), 50, (80, 70, 55))
    # "2048" text
    font_big = get_font(160)
    font_small = get_font(50)
    bbox = draw.textbbox((0,0), "2048", font=font_big)
    tw, th = bbox[2]-bbox[0], bbox[3]-bbox[1]
    draw.text(((512-tw)//2, (512-th)//2 - 30), "2048", fill=(255, 220, 100), font=font_big)
    # "REMIX" subtitle
    bbox2 = draw.textbbox((0,0), "REMIX", font=font_small)
    tw2 = bbox2[2]-bbox2[0]
    draw.text(((512-tw2)//2, (512+th)//2 - 20), "REMIX", fill=(255, 180, 80), font=font_small)
    img.save(os.path.join(STORE_DIR, 'icon_512.png'))
    print("✅ icon_512.png")

# ===== 2. FEATURE GRAPHIC 1024x500 =====
def make_feature():
    img = Image.new('RGB', (1024, 500))
    gradient_bg(img, (30, 30, 60), (80, 50, 100))
    draw = ImageDraw.Draw(img)
    
    # Draw some decorative tiles
    tile_colors = [(237,194,46), (242,177,121), (245,149,99), (246,124,95), (237,207,114)]
    tile_nums = ["2", "4", "8", "16", "64"]
    for i, (col, num) in enumerate(zip(tile_colors, tile_nums)):
        x = 60 + i * 90
        y = 350
        draw_rounded_rect(draw, (x, y, x+75, y+75), 8, col)
        f = get_font(30)
        bb = draw.textbbox((0,0), num, font=f)
        tw = bb[2]-bb[0]
        draw.text((x + (75-tw)//2, y+20), num, fill=(255,255,255), font=f)

    # Title
    font_title = get_font(120)
    draw.text((180, 60), "2048", fill=(255, 220, 100), font=font_title)
    font_sub = get_font(80)
    draw.text((540, 80), "Remix", fill=(255, 180, 120), font=font_sub)
    
    # Tagline
    font_tag = get_font(32)
    draw.text((180, 230), "Swipe. Merge. Conquer.", fill=(200, 200, 220), font=font_tag)
    
    # More decorative tiles on right
    for i, (col, num) in enumerate(zip(tile_colors[::-1], ["2048","512","256","128","32"])):
        x = 560 + i * 90
        y = 350
        draw_rounded_rect(draw, (x, y, x+75, y+75), 8, col)
        f = get_font(20 if len(num)>2 else 30)
        bb = draw.textbbox((0,0), num, font=f)
        tw = bb[2]-bb[0]
        draw.text((x + (75-tw)//2, y+25), num, fill=(255,255,255), font=f)

    img.save(os.path.join(STORE_DIR, 'feature_graphic.png'))
    print("✅ feature_graphic.png")

# ===== 3. SCREENSHOTS 1080x1920 =====
TILE_COLORS = {
    0: (205, 193, 180),
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46),
}

def draw_game_board(draw, board, x0, y0, board_size=900):
    cell = board_size // 4
    pad = 12
    # Board background
    draw_rounded_rect(draw, (x0, y0, x0+board_size, y0+board_size), 12, (187, 173, 160))
    
    for r in range(4):
        for c in range(4):
            val = board[r][c]
            cx = x0 + c * cell + pad
            cy = y0 + r * cell + pad
            color = TILE_COLORS.get(val, (60, 58, 50))
            draw_rounded_rect(draw, (cx, cy, cx+cell-2*pad, cy+cell-2*pad), 8, color)
            if val > 0:
                fs = 60 if val < 100 else (48 if val < 1000 else 36)
                f = get_font(fs)
                txt = str(val)
                bb = draw.textbbox((0,0), txt, font=f)
                tw, th = bb[2]-bb[0], bb[3]-bb[1]
                tc = (119, 110, 101) if val <= 4 else (255, 255, 255)
                draw.text((cx+(cell-2*pad-tw)//2, cy+(cell-2*pad-th)//2), txt, fill=tc, font=f)

def make_screenshot(filename, board, score, title_text="2048 Remix"):
    img = Image.new('RGB', (1080, 1920), (250, 248, 239))
    draw = ImageDraw.Draw(img)
    
    # Status bar area
    draw.rectangle([0, 0, 1080, 80], fill=(187, 173, 160))
    
    # Title
    ft = get_font(72)
    draw.text((90, 130), title_text, fill=(119, 110, 101), font=ft)
    
    # Score box
    draw_rounded_rect(draw, (700, 120, 950, 200), 8, (187, 173, 160))
    fs = get_font(24)
    fb = get_font(40)
    draw.text((770, 125), "SCORE", fill=(238, 228, 218), font=fs)
    stxt = str(score)
    bb = draw.textbbox((0,0), stxt, font=fb)
    draw.text((825 - (bb[2]-bb[0])//2, 150), stxt, fill=(255,255,255), font=fb)
    
    # Board
    draw_game_board(draw, board, 90, 300, 900)
    
    # Bottom hint
    fh = get_font(36)
    draw.text((300, 1300), "⬆️ Swipe to play! ⬆️", fill=(150, 140, 130), font=fh)
    
    img.save(os.path.join(STORE_DIR, filename))
    print(f"✅ {filename}")

def make_screenshots():
    board1 = [
        [2, 4, 8, 16],
        [0, 2, 4, 32],
        [0, 0, 2, 64],
        [0, 0, 0, 2],
    ]
    make_screenshot('screenshot_1.png', board1, 1284)
    
    board2 = [
        [256, 128, 64, 32],
        [512, 64, 16, 8],
        [1024, 32, 8, 4],
        [2048, 16, 4, 2],
    ]
    make_screenshot('screenshot_2.png', board2, 28456)

# ===== RUN ALL =====
make_icon()
make_feature()
make_screenshots()
print("\n🎉 All assets generated!")
