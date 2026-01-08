#!/usr/bin/env python3
"""
Generate preview thumbnails for all template categories
Creates representative preview images for the website gallery
"""

import os
from PIL import Image, ImageDraw, ImageFont
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PREVIEWS_DIR = os.path.join(BASE_DIR, "website", "images", "previews")

# Color schemes matching the PDF templates
PALETTES = [
    {"primary": "#2C3E50", "secondary": "#3498DB", "accent": "#E74C3C", "light": "#ECF0F1", "bg": "#FFFFFF"},
    {"primary": "#1A1A2E", "secondary": "#16213E", "accent": "#E94560", "light": "#F5F5F5", "bg": "#FFFFFF"},
    {"primary": "#2D4059", "secondary": "#EA5455", "accent": "#F07B3F", "light": "#FFD460", "bg": "#FFFFFF"},
    {"primary": "#393E46", "secondary": "#00ADB5", "accent": "#AAD8D3", "light": "#EEEEEE", "bg": "#FFFFFF"},
    {"primary": "#222831", "secondary": "#30475E", "accent": "#F2A365", "light": "#ECECEC", "bg": "#FFFFFF"},
]

# Category information
CATEGORIES = {
    "daily-planners": {"title": "Daily Planners", "count": 30, "icon": "calendar-day"},
    "weekly-planners": {"title": "Weekly Planners", "count": 30, "icon": "calendar-week"},
    "monthly-planners": {"title": "Monthly Planners", "count": 25, "icon": "calendar"},
    "yearly-planners": {"title": "Yearly Planners", "count": 15, "icon": "calendar-alt"},
    "budget-trackers": {"title": "Budget Trackers", "count": 40, "icon": "dollar-sign"},
    "bill-trackers": {"title": "Bill Trackers", "count": 20, "icon": "file-invoice-dollar"},
    "savings-challenges": {"title": "Savings Challenges", "count": 25, "icon": "piggy-bank"},
    "meal-planners": {"title": "Meal Planners", "count": 35, "icon": "utensils"},
    "fitness-trackers": {"title": "Fitness Trackers", "count": 30, "icon": "dumbbell"},
    "habit-trackers": {"title": "Habit Trackers", "count": 40, "icon": "check-circle"},
    "goal-setting": {"title": "Goal Setting", "count": 35, "icon": "bullseye"},
    "todo-lists": {"title": "To-Do Lists", "count": 25, "icon": "tasks"},
    "cleaning-schedules": {"title": "Cleaning Schedules", "count": 30, "icon": "broom"},
    "home-management": {"title": "Home Management", "count": 25, "icon": "home"},
    "travel-planners": {"title": "Travel Planners", "count": 20, "icon": "plane"},
    "self-care": {"title": "Self-Care", "count": 25, "icon": "heart"},
    "reading-logs": {"title": "Reading Logs", "count": 15, "icon": "book"},
    "project-planners": {"title": "Project Planners", "count": 25, "icon": "project-diagram"},
    "student-planners": {"title": "Student Planners", "count": 30, "icon": "graduation-cap"},
    "family-organizers": {"title": "Family Organizers", "count": 25, "icon": "users"},
}


def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def create_category_preview(category_id, category_info, palette, size=(400, 300)):
    """Create a preview thumbnail for a category"""
    width, height = size
    img = Image.new('RGB', (width, height), hex_to_rgb(palette["bg"]))
    draw = ImageDraw.Draw(img)

    # Header bar
    header_height = 50
    draw.rectangle([0, 0, width, header_height], fill=hex_to_rgb(palette["primary"]))

    # Try to use a nice font, fall back to default
    try:
        title_font = ImageFont.truetype("arial.ttf", 20)
        subtitle_font = ImageFont.truetype("arial.ttf", 14)
        small_font = ImageFont.truetype("arial.ttf", 12)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        small_font = ImageFont.load_default()

    # Title text
    title = category_info["title"]
    bbox = draw.textbbox((0, 0), title, font=title_font)
    text_width = bbox[2] - bbox[0]
    draw.text(((width - text_width) // 2, 15), title, fill="white", font=title_font)

    # Content area - simulate template layout
    margin = 20
    content_y = header_height + 15

    # Draw sample lines/grid to simulate planner content
    draw.rectangle([margin, content_y, width//2 - 10, content_y + 30],
                   fill=hex_to_rgb(palette["secondary"]))
    draw.text((margin + 10, content_y + 8), "Schedule", fill="white", font=small_font)

    # Sample lines
    line_y = content_y + 45
    for i in range(6):
        # Checkbox
        draw.rectangle([margin, line_y + i*25, margin + 12, line_y + 12 + i*25],
                      outline=hex_to_rgb(palette["secondary"]), width=2)
        # Line
        draw.line([margin + 20, line_y + 10 + i*25, width//2 - 20, line_y + 10 + i*25],
                 fill=hex_to_rgb(palette["light"]), width=1)

    # Right side - notes section
    notes_x = width//2 + 10
    draw.rectangle([notes_x, content_y, width - margin, content_y + 30],
                   fill=hex_to_rgb(palette["accent"]))
    draw.text((notes_x + 10, content_y + 8), "Notes", fill="white", font=small_font)

    # Notes lines
    for i in range(6):
        draw.line([notes_x, line_y + 10 + i*25, width - margin, line_y + 10 + i*25],
                 fill=hex_to_rgb(palette["light"]), width=1)

    # Footer with count
    footer_y = height - 40
    draw.rectangle([0, footer_y, width, height], fill=hex_to_rgb(palette["light"]))
    count_text = f"{category_info['count']}+ Templates Included"
    bbox = draw.textbbox((0, 0), count_text, font=subtitle_font)
    text_width = bbox[2] - bbox[0]
    draw.text(((width - text_width) // 2, footer_y + 12), count_text,
              fill=hex_to_rgb(palette["primary"]), font=subtitle_font)

    return img


def create_hero_image(size=(1200, 600)):
    """Create a hero image for the homepage"""
    width, height = size
    palette = PALETTES[0]
    img = Image.new('RGB', (width, height), hex_to_rgb(palette["primary"]))
    draw = ImageDraw.Draw(img)

    try:
        large_font = ImageFont.truetype("arial.ttf", 48)
        medium_font = ImageFont.truetype("arial.ttf", 24)
        small_font = ImageFont.truetype("arial.ttf", 18)
    except:
        large_font = ImageFont.load_default()
        medium_font = ImageFont.load_default()
        small_font = ImageFont.load_default()

    # Decorative elements
    for i in range(20):
        x = random.randint(0, width)
        y = random.randint(0, height)
        size_r = random.randint(20, 100)
        alpha_color = hex_to_rgb(palette["secondary"])
        draw.ellipse([x, y, x+size_r, y+size_r], outline=alpha_color, width=2)

    # Main text
    title = "Ultimate Life Organization Bundle"
    bbox = draw.textbbox((0, 0), title, font=large_font)
    text_width = bbox[2] - bbox[0]
    draw.text(((width - text_width) // 2, height//2 - 60), title, fill="white", font=large_font)

    subtitle = "545+ Premium Printable Templates"
    bbox = draw.textbbox((0, 0), subtitle, font=medium_font)
    text_width = bbox[2] - bbox[0]
    draw.text(((width - text_width) // 2, height//2 + 10), subtitle,
              fill=hex_to_rgb(palette["accent"]), font=medium_font)

    tagline = "Planners | Trackers | Organizers | Worksheets"
    bbox = draw.textbbox((0, 0), tagline, font=small_font)
    text_width = bbox[2] - bbox[0]
    draw.text(((width - text_width) // 2, height//2 + 50), tagline,
              fill=hex_to_rgb(palette["light"]), font=small_font)

    return img


def create_testimonial_images():
    """Create placeholder testimonial avatar images"""
    avatars = []
    colors = ["#3498DB", "#E74C3C", "#2ECC71", "#9B59B6", "#F39C12",
              "#1ABC9C", "#E91E63", "#00BCD4", "#FF5722", "#607D8B"]

    for i, color in enumerate(colors):
        img = Image.new('RGB', (100, 100), hex_to_rgb(color))
        draw = ImageDraw.Draw(img)

        # Draw a simple avatar circle
        draw.ellipse([10, 10, 90, 90], fill=hex_to_rgb(color))

        # Add initials
        try:
            font = ImageFont.truetype("arial.ttf", 36)
        except:
            font = ImageFont.load_default()

        initials = ["SM", "JK", "MT", "RW", "AL", "KB", "DH", "EP", "NC", "TG"][i]
        bbox = draw.textbbox((0, 0), initials, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        draw.text(((100 - text_width) // 2, (100 - text_height) // 2 - 5), initials,
                  fill="white", font=font)

        avatars.append((f"avatar-{i+1}.png", img))

    return avatars


def generate_all_previews():
    """Generate all preview images"""
    os.makedirs(PREVIEWS_DIR, exist_ok=True)
    os.makedirs(os.path.join(BASE_DIR, "website", "images", "hero"), exist_ok=True)
    os.makedirs(os.path.join(BASE_DIR, "website", "images", "testimonials"), exist_ok=True)

    count = 0

    # Generate category previews
    print("Generating category previews...")
    for i, (cat_id, cat_info) in enumerate(CATEGORIES.items()):
        palette = PALETTES[i % len(PALETTES)]

        # Main category preview
        img = create_category_preview(cat_id, cat_info, palette)
        img.save(os.path.join(PREVIEWS_DIR, f"{cat_id}-preview.png"))
        count += 1

        # Create 4 additional preview variants per category
        for j in range(4):
            variant_palette = PALETTES[(i + j + 1) % len(PALETTES)]
            img = create_category_preview(cat_id, cat_info, variant_palette, size=(300, 225))
            img.save(os.path.join(PREVIEWS_DIR, f"{cat_id}-{j+1}.png"))
            count += 1

    print(f"  Created {count} category preview images")

    # Generate hero images
    print("Generating hero images...")
    hero = create_hero_image()
    hero.save(os.path.join(BASE_DIR, "website", "images", "hero", "hero-main.png"))
    count += 1

    # Create mobile hero
    hero_mobile = create_hero_image(size=(600, 400))
    hero_mobile.save(os.path.join(BASE_DIR, "website", "images", "hero", "hero-mobile.png"))
    count += 1

    print("  Created 2 hero images")

    # Generate testimonial avatars
    print("Generating testimonial avatars...")
    avatars = create_testimonial_images()
    for filename, img in avatars:
        img.save(os.path.join(BASE_DIR, "website", "images", "testimonials", filename))
        count += 1

    print(f"  Created {len(avatars)} testimonial avatars")

    print(f"\nTOTAL PREVIEW IMAGES: {count}")
    return count


if __name__ == "__main__":
    total = generate_all_previews()
    print(f"\nSuccessfully created {total} preview images!")
