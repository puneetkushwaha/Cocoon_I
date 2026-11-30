from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
import textwrap

# Curated pools of authentic Cocoon product photos
PRODUCT_IMAGE_POOLS = {
    "bags": [
        "public/products/items/sunflower-baguette-shoulder-bag.jpg",
        "public/products/items/chocolate-bow-handbag.jpg",
        "public/products/items/sunflower-crossbody-tote.jpg",
        "public/products/items/sunflower-granny-backpack.jpg",
        "public/products/items/striped-gold-chain-crossbody.jpg",
        "public/products/items/terracotta-floral-pouch.jpg",
    ],
    "bandanas": [
        "public/products/items/burgundy-triangle-bandana.jpg",
        "public/products/items/spiderweb-gothic-bandana.jpg",
    ],
    "belts": [
        "public/products/items/pink-crochet-waist-scarf.jpg",
        "public/products/items/floral-vine-waist-belt.jpg",
        "public/products/items/navy-blue-lace-belt.jpg",
        "public/products/items/white-lace-waist-belt.jpg",
    ],
    "hair-accessories": [
        "public/products/items/candy-festive-crochet-scrunchie.jpg",
        "public/products/items/chunky-ruffled-scrunchie-yellow-cream.jpg",
        "public/products/items/brown-flower-claw-clip.jpg",
        "public/products/items/sunflower-claw-clips.jpg",
        "public/products/items/lilac-mesh-headband.jpg",
        "public/products/items/rose-bell-hair-tie-white.jpg",
        "public/products/items/rose-ponytail-tie-pink.jpg",
        "public/products/items/wine-ruffled-scrunchie.jpg",
    ],
    "keychains": [
        "public/products/items/evil-eye-keychains-bunch.jpg",
        "public/products/items/solo-evil-eye-keychain.jpg",
        "public/products/items/lilac-bow-pearl-keychain.jpg",
        "public/products/items/pink-cherry-bow-keychain.jpg",
        "public/products/items/red-bow-pearl-keychain.jpg",
        "public/products/items/white-rose-twin-buds-charm.jpg",
    ],
    "mobile-covers": [
        "public/products/items/blush-pink-floral-case.jpg",
        "public/products/items/floral-flap-phone-sling.jpg",
        "public/products/items/pastel-cherry-bow-phone-cases.jpg",
        "public/products/items/sage-granny-phone-case.jpg",
    ]
}

def pick_product_image_for_category(category, seed_idx=0):
    cat_key = category.lower().replace(" ", "-") if category else "bags"
    if cat_key not in PRODUCT_IMAGE_POOLS:
        # Fallback keyword match
        if "bag" in cat_key or "tote" in cat_key:
            cat_key = "bags"
        elif "bandana" in cat_key or "scarf" in cat_key:
            cat_key = "bandanas"
        elif "belt" in cat_key or "waist" in cat_key:
            cat_key = "belts"
        elif "hair" in cat_key or "scrunchie" in cat_key or "clip" in cat_key or "headband" in cat_key:
            cat_key = "hair-accessories"
        elif "key" in cat_key or "charm" in cat_key:
            cat_key = "keychains"
        elif "phone" in cat_key or "cover" in cat_key or "sleeve" in cat_key:
            cat_key = "mobile-covers"
        else:
            cat_key = "bags"

    pool = PRODUCT_IMAGE_POOLS[cat_key]
    return pool[seed_idx % len(pool)]

def create_editorial_thumbnail(product_image_path, title, category="ARTISAN GUIDE", output_path="public/blog/thumbnails/thumb.jpg"):
    """
    Generates a high-resolution, branded 1200x675 (16:9) editorial blog cover
    featuring the authentic handcrafted Cocoon product photo with luxury cottagecore styling.
    """
    width, height = 1200, 675
    
    # 1. Base Canvas - Luxury warm linen cream background
    canvas = Image.new("RGB", (width, height), "#FAF5EE")
    draw = ImageDraw.Draw(canvas)
    
    # Decorative double borders
    draw.rectangle([20, 20, width - 20, height - 20], outline="#E8DFC9", width=2)
    draw.rectangle([26, 26, width - 26, height - 26], outline="#F3EDE2", width=1)
    
    # Corner Terracotta Accents
    accent_len = 32
    draw.line([35, 35, 35 + accent_len, 35], fill="#B06B5B", width=2)
    draw.line([35, 35, 35, 35 + accent_len], fill="#B06B5B", width=2)
    draw.line([width - 35, height - 35, width - 35 - accent_len, height - 35], fill="#B06B5B", width=2)
    draw.line([width - 35, height - 35, width - 35, height - 35 - accent_len], fill="#B06B5B", width=2)

    # 2. Product Image
    if os.path.exists(product_image_path):
        prod_img = Image.open(product_image_path).convert("RGBA")
        img_size = 530
        
        # Center-crop product image to square
        w, h = prod_img.size
        min_dim = min(w, h)
        left = (w - min_dim) // 2
        top = (h - min_dim) // 2
        prod_img = prod_img.crop((left, top, left + min_dim, top + min_dim))
        prod_img = prod_img.resize((img_size, img_size), Image.Resampling.LANCZOS)
        
        # Rounded corners mask
        mask = Image.new("L", (img_size, img_size), 0)
        mask_draw = ImageDraw.Draw(mask)
        mask_draw.rounded_rectangle([0, 0, img_size, img_size], radius=28, fill=255)
        
        # Soft ambient shadow
        shadow_margin = 25
        shadow = Image.new("RGBA", (img_size + shadow_margin * 2, img_size + shadow_margin * 2), (0, 0, 0, 0))
        shadow_draw = ImageDraw.Draw(shadow)
        shadow_draw.rounded_rectangle(
            [shadow_margin, shadow_margin + 8, img_size + shadow_margin, img_size + shadow_margin + 8],
            radius=28,
            fill=(44, 38, 35, 55)
        )
        shadow = shadow.filter(ImageFilter.GaussianBlur(radius=16))
        
        pos_x = 65
        pos_y = (height - img_size) // 2
        canvas.paste(shadow, (pos_x - shadow_margin, pos_y - shadow_margin), shadow)
        canvas.paste(prod_img.convert("RGB"), (pos_x, pos_y), mask)
        
        # Clean stroke border around product
        draw.rounded_rectangle([pos_x, pos_y, pos_x + img_size, pos_y + img_size], radius=28, outline="#D8CDBC", width=2)

    # 3. Typography
    text_x = 640
    
    font_paths_serif = [
        "C:\\Windows\\Fonts\\georgia.ttf",
        "C:\\Windows\\Fonts\\times.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    ]
    font_paths_sans = [
        "C:\\Windows\\Fonts\\arial.ttf",
        "C:\\Windows\\Fonts\\segoeui.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    ]
    
    font_badge = None
    font_sub = None
    for p in font_paths_sans:
        if os.path.exists(p):
            font_badge = ImageFont.truetype(p, 14)
            font_sub = ImageFont.truetype(p, 15)
            break
    else:
        font_badge = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    font_title = None
    for p in font_paths_serif:
        if os.path.exists(p):
            font_title = ImageFont.truetype(p, 36)
            break
    else:
        font_title = ImageFont.load_default()

    # Category Pill Badge
    badge_text = f"COCOON ATELIER  •  {category.upper()}"
    draw.rounded_rectangle([text_x, 95, text_x + 360, 130], radius=18, fill="#FAF0ED", outline="#ECCEC7", width=1)
    draw.text((text_x + 18, 103), badge_text, fill="#B06B5B", font=font_badge)

    # Clean title text (replace unicode hyphens/quotes for safe rendering)
    clean_title = (
        title.replace("\u2011", "-")
             .replace("\u2019", "'")
             .replace("\u2018", "'")
             .replace("\u201c", '"')
             .replace("\u201d", '"')
             .replace("—", "-")
    )
    wrapped_lines = textwrap.wrap(clean_title, width=24)[:4]
    cur_y = 165
    for line in wrapped_lines:
        draw.text((text_x, cur_y), line, fill="#2C2623", font=font_title)
        cur_y += 48

    # Terracotta divider bar
    cur_y += 20
    draw.line([text_x, cur_y, text_x + 140, cur_y], fill="#B06B5B", width=2)
    cur_y += 24
    
    sub_lines = [
        "100% Organic Milk Cotton • Handcrafted in India",
        "Curated Editorial by Mehak Agarwal",
        "gococoon.store"
    ]
    for sub in sub_lines:
        draw.text((text_x, cur_y), sub, fill="#786B63", font=font_sub)
        cur_y += 26

    # 4. Save output image
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
    canvas.save(output_path, quality=90, optimize=True)
    return output_path
