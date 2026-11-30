import re
import os
import sys

# Add scripts directory to path
sys.path.insert(0, os.path.dirname(__file__))
from generate_blog_thumbnail import create_editorial_thumbnail, pick_product_image_for_category, PRODUCT_IMAGE_POOLS

def main():
    blog_file = "src/data/blogPosts.js"
    with open(blog_file, "r", encoding="utf-8") as f:
        content = f.read()

    # Match each blog post object block
    # Simple regex to extract slug, title, and relatedCategory
    pattern = re.compile(
        r'(\{\s*slug:\s*["\']([^"\']+)["\'],\s*title:\s*["\']([^"\']+)["\'][^}]+?image:\s*["\']([^"\']+)["\'][^}]+?\})',
        re.DOTALL
    )

    matches = list(pattern.finditer(content))
    print(f"Found {len(matches)} blog posts to process.")

    used_images_count = {}
    updated_content = content

    for idx, match in enumerate(matches):
        full_block = match.group(1)
        slug = match.group(2)
        title = match.group(3)
        old_image = match.group(4)

        # Detect category from block
        cat_match = re.search(r'relatedCategory:\s*["\']([^"\']+)["\']', full_block)
        category = cat_match.group(1) if cat_match else "bags"

        # Pick a product image from the pool based on category and index
        prod_img_path = pick_product_image_for_category(category, seed_idx=idx)
        used_images_count[prod_img_path] = used_images_count.get(prod_img_path, 0) + 1

        output_filename = f"{slug}.jpg"
        output_filepath = os.path.join("public", "blog", "thumbnails", output_filename)
        public_image_url = f"/blog/thumbnails/{output_filename}"

        print(f"[{idx+1}/{len(matches)}] Generating thumbnail for '{slug}' -> Product: {os.path.basename(prod_img_path)}")
        create_editorial_thumbnail(
            product_image_path=prod_img_path,
            title=title,
            category=category.replace("-", " ").upper(),
            output_path=output_filepath
        )

        # Replace image in the specific block
        updated_block = full_block.replace(
            f'image: "{old_image}"', f'image: "{public_image_url}"'
        ).replace(
            f"image: '{old_image}'", f'image: "{public_image_url}"'
        )

        updated_content = updated_content.replace(full_block, updated_block)

    with open(blog_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(updated_content)

    print("\nSuccessfully updated all blog posts with custom product-featured editorial thumbnails!")
    print(f"Unique product images utilized across pool: {len(used_images_count)}")

if __name__ == "__main__":
    main()
