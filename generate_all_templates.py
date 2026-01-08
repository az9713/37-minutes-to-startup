#!/usr/bin/env python3
"""
Ultimate Life Organization Bundle - Template Generator
Generates 500+ unique PDF templates across 20 categories
"""

import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import random

# Base directory for products
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PRODUCTS_DIR = os.path.join(BASE_DIR, "products")

# Color palettes for variety
PALETTES = [
    {"primary": colors.HexColor("#2C3E50"), "secondary": colors.HexColor("#3498DB"), "accent": colors.HexColor("#E74C3C"), "light": colors.HexColor("#ECF0F1")},
    {"primary": colors.HexColor("#1A1A2E"), "secondary": colors.HexColor("#16213E"), "accent": colors.HexColor("#E94560"), "light": colors.HexColor("#F5F5F5")},
    {"primary": colors.HexColor("#2D4059"), "secondary": colors.HexColor("#EA5455"), "accent": colors.HexColor("#F07B3F"), "light": colors.HexColor("#FFD460")},
    {"primary": colors.HexColor("#393E46"), "secondary": colors.HexColor("#00ADB5"), "accent": colors.HexColor("#AAD8D3"), "light": colors.HexColor("#EEEEEE")},
    {"primary": colors.HexColor("#222831"), "secondary": colors.HexColor("#30475E"), "accent": colors.HexColor("#F2A365"), "light": colors.HexColor("#ECECEC")},
    {"primary": colors.HexColor("#5C3D2E"), "secondary": colors.HexColor("#B85C38"), "accent": colors.HexColor("#E0C097"), "light": colors.HexColor("#F7F1E5")},
    {"primary": colors.HexColor("#303841"), "secondary": colors.HexColor("#3A4750"), "accent": colors.HexColor("#00ADB5"), "light": colors.HexColor("#EEEEEE")},
    {"primary": colors.HexColor("#2B2E4A"), "secondary": colors.HexColor("#E84545"), "accent": colors.HexColor("#903749"), "light": colors.HexColor("#F5F5F5")},
]

def get_random_palette():
    return random.choice(PALETTES)

class TemplateGenerator:
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self.count = 0

    def create_header(self, c, width, height, title, subtitle="", palette=None):
        """Create a styled header for templates"""
        if palette is None:
            palette = get_random_palette()

        # Header background
        c.setFillColor(palette["primary"])
        c.rect(0, height - 1.2*inch, width, 1.2*inch, fill=1)

        # Title
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 24)
        c.drawCentredString(width/2, height - 0.7*inch, title)

        if subtitle:
            c.setFont("Helvetica", 12)
            c.drawCentredString(width/2, height - 1*inch, subtitle)

        return palette

    def create_grid(self, c, x, y, rows, cols, cell_width, cell_height, headers=None, palette=None):
        """Create a grid/table structure"""
        if palette is None:
            palette = get_random_palette()

        # Draw grid
        for i in range(rows + 1):
            c.setStrokeColor(palette["secondary"])
            c.setLineWidth(0.5)
            c.line(x, y - i*cell_height, x + cols*cell_width, y - i*cell_height)

        for j in range(cols + 1):
            c.line(x + j*cell_width, y, x + j*cell_width, y - rows*cell_height)

        # Add headers if provided
        if headers:
            c.setFillColor(palette["secondary"])
            c.rect(x, y - cell_height, cols*cell_width, cell_height, fill=1)
            c.setFillColor(colors.white)
            c.setFont("Helvetica-Bold", 10)
            for idx, header in enumerate(headers):
                c.drawCentredString(x + (idx + 0.5)*cell_width, y - cell_height + 0.3*cell_height, header)

    def create_checkbox_list(self, c, x, y, items, palette=None):
        """Create a list with checkboxes"""
        if palette is None:
            palette = get_random_palette()

        c.setFont("Helvetica", 11)
        for idx, item in enumerate(items):
            box_y = y - idx * 0.35*inch
            # Checkbox
            c.setStrokeColor(palette["secondary"])
            c.setLineWidth(1)
            c.rect(x, box_y - 0.12*inch, 0.15*inch, 0.15*inch)
            # Text
            c.setFillColor(palette["primary"])
            c.drawString(x + 0.25*inch, box_y - 0.1*inch, item)

    def create_lined_section(self, c, x, y, width, num_lines, line_spacing=0.35, palette=None):
        """Create lined writing area"""
        if palette is None:
            palette = get_random_palette()

        c.setStrokeColor(palette["light"])
        c.setLineWidth(0.5)
        for i in range(num_lines):
            line_y = y - i * line_spacing * inch
            c.line(x, line_y, x + width, line_y)

    # ==================== DAILY PLANNERS ====================
    def generate_daily_planners(self):
        """Generate 30+ daily planner templates"""
        folder = os.path.join(PRODUCTS_DIR, "daily-planners")
        templates = [
            ("daily-minimal", "Minimal Daily Planner", "Clean and simple layout"),
            ("daily-hourly", "Hourly Daily Planner", "Hour-by-hour scheduling"),
            ("daily-timeblocked", "Time-Blocked Daily", "Focus blocks for deep work"),
            ("daily-priorities", "Priority-Focused Daily", "Top 3 priorities approach"),
            ("daily-wellness", "Wellness Daily Planner", "With self-care tracking"),
            ("daily-gratitude", "Gratitude Daily Planner", "Start with thankfulness"),
            ("daily-productivity", "Productivity Powerhouse", "Maximum efficiency layout"),
            ("daily-creative", "Creative Daily Planner", "Space for ideas and inspiration"),
            ("daily-student", "Student Daily Planner", "Class and study focused"),
            ("daily-work", "Professional Daily Planner", "Meeting and task oriented"),
            ("daily-mom", "Busy Parent Daily", "Family schedule included"),
            ("daily-fitness", "Fitness-Focused Daily", "Workout and meals integrated"),
            ("daily-mindful", "Mindful Daily Planner", "Intention setting included"),
            ("daily-goal", "Goal-Driven Daily", "Connected to weekly goals"),
            ("daily-simple", "Ultra-Simple Daily", "Just the essentials"),
            ("daily-detailed", "Detailed Daily Planner", "Every minute accounted"),
            ("daily-reflection", "Reflective Daily", "Morning and evening reflection"),
            ("daily-habit", "Habit-Tracking Daily", "Daily habits built in"),
            ("daily-energy", "Energy Management Daily", "Track your energy levels"),
            ("daily-focus", "Focus Session Daily", "Pomodoro-style blocks"),
            ("daily-meeting", "Meeting-Heavy Daily", "Conference call friendly"),
            ("daily-remote", "Remote Work Daily", "Work from home optimized"),
            ("daily-entrepreneur", "Entrepreneur Daily", "Business tasks and goals"),
            ("daily-teacher", "Teacher Daily Planner", "Lesson planning included"),
            ("daily-nurse", "Healthcare Worker Daily", "Shift-based scheduling"),
            ("daily-artist", "Artist Daily Planner", "Creative project tracking"),
            ("daily-writer", "Writer's Daily Planner", "Word count and deadlines"),
            ("daily-sales", "Sales Rep Daily", "Calls and follow-ups"),
            ("daily-manager", "Manager Daily Planner", "Team tasks and 1:1s"),
            ("daily-executive", "Executive Daily Brief", "Strategic focus areas"),
        ]

        for template_id, title, subtitle in templates:
            self.create_daily_template(folder, template_id, title, subtitle)
            self.count += 1

    def create_daily_template(self, folder, template_id, title, subtitle):
        """Create a single daily planner template"""
        filepath = os.path.join(folder, f"{template_id}.pdf")
        c = canvas.Canvas(filepath, pagesize=letter)
        width, height = letter
        palette = get_random_palette()

        self.create_header(c, width, height, title, subtitle, palette)

        # Date field
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 12)
        c.drawString(0.5*inch, height - 1.6*inch, "Date: ____________________")

        # Schedule section
        c.setFont("Helvetica-Bold", 14)
        c.drawString(0.5*inch, height - 2*inch, "TODAY'S SCHEDULE")

        # Time slots
        c.setFont("Helvetica", 10)
        times = ["6:00 AM", "7:00 AM", "8:00 AM", "9:00 AM", "10:00 AM", "11:00 AM",
                 "12:00 PM", "1:00 PM", "2:00 PM", "3:00 PM", "4:00 PM", "5:00 PM",
                 "6:00 PM", "7:00 PM", "8:00 PM"]

        y_pos = height - 2.4*inch
        for time in times:
            c.setFillColor(palette["secondary"])
            c.drawString(0.5*inch, y_pos, time)
            c.setStrokeColor(palette["light"])
            c.line(1.3*inch, y_pos - 0.05*inch, 4*inch, y_pos - 0.05*inch)
            y_pos -= 0.4*inch

        # Right side - Tasks and Notes
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 14)
        c.drawString(4.5*inch, height - 2*inch, "TOP PRIORITIES")

        # Priority checkboxes
        priorities = ["", "", ""]
        y_pos = height - 2.5*inch
        for i, _ in enumerate(priorities):
            c.setStrokeColor(palette["accent"])
            c.rect(4.5*inch, y_pos, 0.2*inch, 0.2*inch)
            c.setStrokeColor(palette["light"])
            c.line(4.8*inch, y_pos + 0.05*inch, 7.5*inch, y_pos + 0.05*inch)
            y_pos -= 0.5*inch

        # To-Do section
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 14)
        c.drawString(4.5*inch, y_pos - 0.3*inch, "TO-DO LIST")

        y_pos -= 0.8*inch
        for i in range(8):
            c.setStrokeColor(palette["secondary"])
            c.rect(4.5*inch, y_pos, 0.15*inch, 0.15*inch)
            c.setStrokeColor(palette["light"])
            c.line(4.75*inch, y_pos + 0.05*inch, 7.5*inch, y_pos + 0.05*inch)
            y_pos -= 0.35*inch

        # Notes section at bottom
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 14)
        c.drawString(4.5*inch, y_pos - 0.3*inch, "NOTES")

        y_pos -= 0.7*inch
        for i in range(4):
            c.setStrokeColor(palette["light"])
            c.line(4.5*inch, y_pos, 7.5*inch, y_pos)
            y_pos -= 0.35*inch

        # Footer
        c.setFillColor(palette["secondary"])
        c.setFont("Helvetica-Oblique", 8)
        c.drawCentredString(width/2, 0.5*inch, "Ultimate Life Organization Bundle | www.lifeorgbundle.com")

        c.save()

    # ==================== WEEKLY PLANNERS ====================
    def generate_weekly_planners(self):
        """Generate 30+ weekly planner templates"""
        folder = os.path.join(PRODUCTS_DIR, "weekly-planners")
        templates = [
            ("weekly-vertical", "Vertical Weekly Planner", "Day columns side by side"),
            ("weekly-horizontal", "Horizontal Weekly Layout", "Days stacked vertically"),
            ("weekly-2page", "Two-Page Weekly Spread", "Full spread view"),
            ("weekly-goals", "Goal-Focused Weekly", "Weekly goals prominent"),
            ("weekly-minimal", "Minimal Weekly Planner", "Clean and simple"),
            ("weekly-detailed", "Detailed Weekly Planner", "Hour-by-hour weekly"),
            ("weekly-habit", "Habit Tracker Weekly", "Daily habits included"),
            ("weekly-meal", "Meal Planning Weekly", "Meals integrated"),
            ("weekly-fitness", "Fitness Weekly Planner", "Workout schedule"),
            ("weekly-work", "Work Week Planner", "Monday-Friday focus"),
            ("weekly-family", "Family Weekly Planner", "Multiple family members"),
            ("weekly-student", "Student Weekly Planner", "Class schedule focused"),
            ("weekly-project", "Project Weekly Planner", "Task breakdown view"),
            ("weekly-review", "Weekly Review Planner", "Reflection built in"),
            ("weekly-priorities", "Priority Matrix Weekly", "Urgent/Important grid"),
            ("weekly-timeblock", "Time-Blocked Weekly", "Focus time scheduling"),
            ("weekly-creative", "Creative Weekly Planner", "Inspiration space"),
            ("weekly-wellness", "Wellness Weekly Tracker", "Self-care focus"),
            ("weekly-budget", "Budget Weekly Planner", "Spending tracking"),
            ("weekly-social", "Social Calendar Weekly", "Events and meetups"),
            ("weekly-content", "Content Creator Weekly", "Post planning"),
            ("weekly-sales", "Sales Weekly Planner", "Pipeline and calls"),
            ("weekly-teacher", "Teacher Weekly Planner", "Lesson scheduling"),
            ("weekly-simple", "Super Simple Weekly", "Bare essentials"),
            ("weekly-colorful", "Colorful Weekly Planner", "Bright and fun"),
            ("weekly-professional", "Executive Weekly", "Business focused"),
            ("weekly-parent", "Parent Weekly Planner", "Kid activities"),
            ("weekly-gratitude", "Gratitude Weekly", "Daily thankfulness"),
            ("weekly-reflection", "Reflective Weekly", "Week review space"),
            ("weekly-energy", "Energy Tracking Weekly", "Monitor energy levels"),
        ]

        for template_id, title, subtitle in templates:
            self.create_weekly_template(folder, template_id, title, subtitle)
            self.count += 1

    def create_weekly_template(self, folder, template_id, title, subtitle):
        """Create a single weekly planner template"""
        filepath = os.path.join(folder, f"{template_id}.pdf")
        c = canvas.Canvas(filepath, pagesize=letter)
        width, height = letter
        palette = get_random_palette()

        self.create_header(c, width, height, title, subtitle, palette)

        # Week of field
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 12)
        c.drawString(0.5*inch, height - 1.6*inch, "Week of: ____________________")

        # Weekly goals section
        c.setFont("Helvetica-Bold", 12)
        c.drawString(4.5*inch, height - 1.6*inch, "THIS WEEK'S GOALS:")

        y_pos = height - 1.9*inch
        for i in range(3):
            c.setStrokeColor(palette["accent"])
            c.rect(4.5*inch, y_pos, 0.15*inch, 0.15*inch)
            c.setStrokeColor(palette["light"])
            c.line(4.75*inch, y_pos + 0.05*inch, 7.5*inch, y_pos + 0.05*inch)
            y_pos -= 0.3*inch

        # Days of the week grid
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        day_width = (width - 1*inch) / 4
        day_height = (height - 4*inch) / 2

        c.setFont("Helvetica-Bold", 11)

        # First row: Mon-Thu
        for i, day in enumerate(days[:4]):
            x = 0.5*inch + i * day_width
            y = height - 3*inch

            # Day header
            c.setFillColor(palette["secondary"])
            c.rect(x, y, day_width - 0.1*inch, 0.3*inch, fill=1)
            c.setFillColor(colors.white)
            c.drawCentredString(x + day_width/2 - 0.05*inch, y + 0.08*inch, day)

            # Day box
            c.setStrokeColor(palette["secondary"])
            c.rect(x, y - day_height, day_width - 0.1*inch, day_height)

            # Lines inside
            c.setStrokeColor(palette["light"])
            for j in range(8):
                line_y = y - 0.35*inch - j * 0.35*inch
                c.line(x + 0.1*inch, line_y, x + day_width - 0.2*inch, line_y)

        # Second row: Fri-Sun + Notes
        for i, day in enumerate(days[4:]):
            x = 0.5*inch + i * day_width
            y = height - 3*inch - day_height - 0.3*inch

            # Day header
            c.setFillColor(palette["secondary"])
            c.rect(x, y, day_width - 0.1*inch, 0.3*inch, fill=1)
            c.setFillColor(colors.white)
            c.drawCentredString(x + day_width/2 - 0.05*inch, y + 0.08*inch, day)

            # Day box
            c.setStrokeColor(palette["secondary"])
            c.rect(x, y - day_height, day_width - 0.1*inch, day_height)

            # Lines inside
            c.setStrokeColor(palette["light"])
            for j in range(8):
                line_y = y - 0.35*inch - j * 0.35*inch
                c.line(x + 0.1*inch, line_y, x + day_width - 0.2*inch, line_y)

        # Notes section
        x = 0.5*inch + 3 * day_width
        y = height - 3*inch - day_height - 0.3*inch
        c.setFillColor(palette["accent"])
        c.rect(x, y, day_width - 0.1*inch, 0.3*inch, fill=1)
        c.setFillColor(colors.white)
        c.drawCentredString(x + day_width/2 - 0.05*inch, y + 0.08*inch, "Notes")
        c.setStrokeColor(palette["accent"])
        c.rect(x, y - day_height, day_width - 0.1*inch, day_height)

        # Footer
        c.setFillColor(palette["secondary"])
        c.setFont("Helvetica-Oblique", 8)
        c.drawCentredString(width/2, 0.5*inch, "Ultimate Life Organization Bundle | www.lifeorgbundle.com")

        c.save()

    # ==================== MONTHLY PLANNERS ====================
    def generate_monthly_planners(self):
        """Generate 25+ monthly planner templates"""
        folder = os.path.join(PRODUCTS_DIR, "monthly-planners")
        templates = [
            ("monthly-calendar", "Monthly Calendar View", "Traditional calendar layout"),
            ("monthly-goals", "Goal-Setting Monthly", "Monthly objectives focus"),
            ("monthly-overview", "Monthly Overview Planner", "Big picture view"),
            ("monthly-tracker", "Monthly Tracker Page", "Habits and goals"),
            ("monthly-minimal", "Minimal Monthly Planner", "Clean design"),
            ("monthly-detailed", "Detailed Monthly Planner", "Comprehensive layout"),
            ("monthly-budget", "Monthly Budget Planner", "Financial focus"),
            ("monthly-habit", "Monthly Habit Tracker", "30-day tracking"),
            ("monthly-mood", "Monthly Mood Tracker", "Emotional wellness"),
            ("monthly-fitness", "Fitness Monthly Planner", "Workout calendar"),
            ("monthly-meal", "Monthly Meal Planner", "30-day meal planning"),
            ("monthly-project", "Project Monthly View", "Milestone tracking"),
            ("monthly-reflection", "Monthly Reflection Page", "Review and plan"),
            ("monthly-family", "Family Monthly Calendar", "Everyone's schedule"),
            ("monthly-work", "Work Monthly Planner", "Professional focus"),
            ("monthly-student", "Student Monthly Planner", "Academic calendar"),
            ("monthly-content", "Content Calendar Monthly", "Social media planning"),
            ("monthly-sales", "Sales Monthly Tracker", "Pipeline overview"),
            ("monthly-wellness", "Wellness Monthly Check", "Self-care tracking"),
            ("monthly-reading", "Reading Monthly Log", "Book goals"),
            ("monthly-savings", "Savings Monthly Tracker", "Financial goals"),
            ("monthly-gratitude", "Gratitude Monthly Log", "Daily thankfulness"),
            ("monthly-creative", "Creative Monthly Planner", "Project planning"),
            ("monthly-simple", "Simple Monthly Page", "Just the basics"),
            ("monthly-colorful", "Colorful Monthly Calendar", "Bright and fun"),
        ]

        for template_id, title, subtitle in templates:
            self.create_monthly_template(folder, template_id, title, subtitle)
            self.count += 1

    def create_monthly_template(self, folder, template_id, title, subtitle):
        """Create a single monthly planner template"""
        filepath = os.path.join(folder, f"{template_id}.pdf")
        c = canvas.Canvas(filepath, pagesize=letter)
        width, height = letter
        palette = get_random_palette()

        self.create_header(c, width, height, title, subtitle, palette)

        # Month field
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 14)
        c.drawString(0.5*inch, height - 1.6*inch, "Month: ____________________    Year: ________")

        # Calendar grid
        days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
        cell_width = (width - 1*inch) / 7
        cell_height = 0.9*inch

        start_y = height - 2.2*inch

        # Day headers
        for i, day in enumerate(days):
            x = 0.5*inch + i * cell_width
            c.setFillColor(palette["secondary"])
            c.rect(x, start_y, cell_width, 0.35*inch, fill=1)
            c.setFillColor(colors.white)
            c.setFont("Helvetica-Bold", 10)
            c.drawCentredString(x + cell_width/2, start_y + 0.1*inch, day)

        # Calendar cells (6 rows for dates)
        for row in range(6):
            for col in range(7):
                x = 0.5*inch + col * cell_width
                y = start_y - 0.35*inch - row * cell_height
                c.setStrokeColor(palette["secondary"])
                c.setLineWidth(0.5)
                c.rect(x, y - cell_height, cell_width, cell_height)

        # Monthly goals section at bottom
        goals_y = start_y - 0.35*inch - 6 * cell_height - 0.3*inch
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 12)
        c.drawString(0.5*inch, goals_y, "MONTHLY GOALS:")

        # Goal lines
        for i in range(3):
            c.setStrokeColor(palette["accent"])
            c.rect(0.5*inch, goals_y - 0.35*inch - i*0.3*inch, 0.15*inch, 0.15*inch)
            c.setStrokeColor(palette["light"])
            c.line(0.75*inch, goals_y - 0.3*inch - i*0.3*inch, 3.5*inch, goals_y - 0.3*inch - i*0.3*inch)

        # Notes section
        c.setFillColor(palette["primary"])
        c.drawString(4.5*inch, goals_y, "NOTES:")
        for i in range(3):
            c.setStrokeColor(palette["light"])
            c.line(4.5*inch, goals_y - 0.35*inch - i*0.3*inch, 7.5*inch, goals_y - 0.35*inch - i*0.3*inch)

        # Footer
        c.setFillColor(palette["secondary"])
        c.setFont("Helvetica-Oblique", 8)
        c.drawCentredString(width/2, 0.5*inch, "Ultimate Life Organization Bundle | www.lifeorgbundle.com")

        c.save()

    # ==================== YEARLY PLANNERS ====================
    def generate_yearly_planners(self):
        """Generate 15+ yearly planner templates"""
        folder = os.path.join(PRODUCTS_DIR, "yearly-planners")
        templates = [
            ("yearly-overview", "Year at a Glance", "12-month overview"),
            ("yearly-goals", "Yearly Goals Planner", "Annual objectives"),
            ("yearly-quarters", "Quarterly Planning Page", "Q1-Q4 breakdown"),
            ("yearly-vision", "Vision Board Planner", "Dream big layout"),
            ("yearly-milestones", "Milestone Tracker Yearly", "Key achievements"),
            ("yearly-review", "Year End Review", "Reflection template"),
            ("yearly-birthday", "Birthday & Anniversary Log", "Important dates"),
            ("yearly-budget", "Annual Budget Planner", "Yearly finances"),
            ("yearly-habits", "Yearly Habit Overview", "Long-term tracking"),
            ("yearly-reading", "Annual Reading Goals", "Book list for year"),
            ("yearly-travel", "Travel Planning Yearly", "Vacation schedule"),
            ("yearly-project", "Project Roadmap Yearly", "Major initiatives"),
            ("yearly-health", "Health Goals Yearly", "Wellness planning"),
            ("yearly-financial", "Financial Goals Yearly", "Money milestones"),
            ("yearly-personal", "Personal Growth Yearly", "Self-improvement"),
        ]

        for template_id, title, subtitle in templates:
            self.create_yearly_template(folder, template_id, title, subtitle)
            self.count += 1

    def create_yearly_template(self, folder, template_id, title, subtitle):
        """Create a single yearly planner template"""
        filepath = os.path.join(folder, f"{template_id}.pdf")
        c = canvas.Canvas(filepath, pagesize=letter)
        width, height = letter
        palette = get_random_palette()

        self.create_header(c, width, height, title, subtitle, palette)

        # Year field
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 16)
        c.drawString(0.5*inch, height - 1.6*inch, "Year: ________")

        # 12-month mini calendars
        months = ["January", "February", "March", "April", "May", "June",
                  "July", "August", "September", "October", "November", "December"]

        cal_width = (width - 1.5*inch) / 4
        cal_height = 1.3*inch

        for idx, month in enumerate(months):
            row = idx // 4
            col = idx % 4
            x = 0.5*inch + col * cal_width + col * 0.1*inch
            y = height - 2.2*inch - row * (cal_height + 0.4*inch)

            # Month header
            c.setFillColor(palette["secondary"])
            c.setFont("Helvetica-Bold", 9)
            c.drawString(x, y, month)

            # Mini calendar box
            c.setStrokeColor(palette["secondary"])
            c.rect(x, y - cal_height, cal_width - 0.1*inch, cal_height - 0.15*inch)

            # Day headers
            c.setFont("Helvetica", 6)
            c.setFillColor(palette["primary"])
            day_labels = ["S", "M", "T", "W", "T", "F", "S"]
            day_cell = (cal_width - 0.2*inch) / 7
            for i, d in enumerate(day_labels):
                c.drawCentredString(x + 0.05*inch + i * day_cell + day_cell/2, y - 0.25*inch, d)

        # Goals section
        goals_y = height - 2.2*inch - 3 * (cal_height + 0.4*inch) - 0.5*inch
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 14)
        c.drawString(0.5*inch, goals_y, "YEARLY GOALS")

        c.setFont("Helvetica-Bold", 10)
        c.drawString(0.5*inch, goals_y - 0.4*inch, "Q1:")
        c.drawString(4.2*inch, goals_y - 0.4*inch, "Q2:")
        c.drawString(0.5*inch, goals_y - 0.9*inch, "Q3:")
        c.drawString(4.2*inch, goals_y - 0.9*inch, "Q4:")

        # Lines for goals
        c.setStrokeColor(palette["light"])
        c.line(0.8*inch, goals_y - 0.45*inch, 3.8*inch, goals_y - 0.45*inch)
        c.line(4.5*inch, goals_y - 0.45*inch, 7.5*inch, goals_y - 0.45*inch)
        c.line(0.8*inch, goals_y - 0.95*inch, 3.8*inch, goals_y - 0.95*inch)
        c.line(4.5*inch, goals_y - 0.95*inch, 7.5*inch, goals_y - 0.95*inch)

        # Footer
        c.setFillColor(palette["secondary"])
        c.setFont("Helvetica-Oblique", 8)
        c.drawCentredString(width/2, 0.5*inch, "Ultimate Life Organization Bundle | www.lifeorgbundle.com")

        c.save()

    # ==================== BUDGET TRACKERS ====================
    def generate_budget_trackers(self):
        """Generate 40+ budget tracker templates"""
        folder = os.path.join(PRODUCTS_DIR, "budget-trackers")
        templates = [
            ("budget-monthly", "Monthly Budget Tracker", "Income and expenses"),
            ("budget-weekly", "Weekly Spending Log", "Daily expense tracking"),
            ("budget-biweekly", "Bi-Weekly Budget", "Paycheck to paycheck"),
            ("budget-zero", "Zero-Based Budget", "Every dollar has a job"),
            ("budget-envelope", "Envelope Budget System", "Category budgeting"),
            ("budget-5050", "50/30/20 Budget", "Needs/Wants/Savings"),
            ("budget-paycheck", "Paycheck Budget Planner", "Per paycheck planning"),
            ("budget-expense", "Expense Tracker Log", "Detailed spending"),
            ("budget-income", "Income Tracker", "Multiple income sources"),
            ("budget-variable", "Variable Expense Tracker", "Fluctuating costs"),
            ("budget-fixed", "Fixed Expense List", "Recurring bills"),
            ("budget-annual", "Annual Budget Overview", "Yearly planning"),
            ("budget-quarterly", "Quarterly Budget Review", "3-month check-in"),
            ("budget-category", "Category Budget Sheets", "By spending type"),
            ("budget-household", "Household Budget", "Family finances"),
            ("budget-personal", "Personal Budget Tracker", "Individual finances"),
            ("budget-student", "Student Budget Planner", "College finances"),
            ("budget-couple", "Couple's Budget Sheet", "Shared finances"),
            ("budget-single", "Single Income Budget", "One income household"),
            ("budget-dual", "Dual Income Budget", "Two earners"),
            ("budget-groceries", "Grocery Budget Tracker", "Food spending"),
            ("budget-entertainment", "Entertainment Budget", "Fun money tracking"),
            ("budget-transportation", "Transportation Budget", "Car and transit"),
            ("budget-utilities", "Utilities Budget Tracker", "Monthly bills"),
            ("budget-subscription", "Subscription Tracker", "Recurring services"),
            ("budget-cash", "Cash Flow Tracker", "Money in and out"),
            ("budget-spending", "Spending Analysis Sheet", "Where money goes"),
            ("budget-comparison", "Budget vs Actual", "Plan vs reality"),
            ("budget-surplus", "Surplus Allocation", "Extra money planning"),
            ("budget-deficit", "Deficit Recovery Plan", "Getting back on track"),
            ("budget-emergency", "Emergency Fund Tracker", "Rainy day savings"),
            ("budget-vacation", "Vacation Budget Planner", "Trip saving"),
            ("budget-holiday", "Holiday Budget Tracker", "Gift and event spending"),
            ("budget-wedding", "Wedding Budget Planner", "Big day finances"),
            ("budget-baby", "Baby Budget Planner", "New parent expenses"),
            ("budget-home", "Home Buying Budget", "Down payment and costs"),
            ("budget-renovation", "Renovation Budget", "Home improvement"),
            ("budget-car", "Car Purchase Budget", "Vehicle buying"),
            ("budget-minimal", "Minimalist Budget", "Simple tracking"),
            ("budget-detailed", "Detailed Budget Master", "Comprehensive view"),
        ]

        for template_id, title, subtitle in templates:
            self.create_budget_template(folder, template_id, title, subtitle)
            self.count += 1

    def create_budget_template(self, folder, template_id, title, subtitle):
        """Create a single budget tracker template"""
        filepath = os.path.join(folder, f"{template_id}.pdf")
        c = canvas.Canvas(filepath, pagesize=letter)
        width, height = letter
        palette = get_random_palette()

        self.create_header(c, width, height, title, subtitle, palette)

        # Period field
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 12)
        c.drawString(0.5*inch, height - 1.6*inch, "Period: ____________________")

        # Income section
        c.setFillColor(palette["secondary"])
        c.rect(0.5*inch, height - 2.1*inch, 3.3*inch, 0.3*inch, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(0.6*inch, height - 2*inch, "INCOME")

        # Income rows
        income_items = ["Salary/Wages", "Side Income", "Other Income", "TOTAL INCOME"]
        y = height - 2.5*inch
        for item in income_items:
            c.setFillColor(palette["primary"])
            c.setFont("Helvetica", 10)
            c.drawString(0.6*inch, y, item)
            c.setStrokeColor(palette["light"])
            c.line(2.2*inch, y - 0.05*inch, 3.7*inch, y - 0.05*inch)
            y -= 0.35*inch

        # Expenses section
        c.setFillColor(palette["accent"])
        c.rect(0.5*inch, y - 0.3*inch, 3.3*inch, 0.3*inch, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(0.6*inch, y - 0.2*inch, "EXPENSES")

        # Expense categories
        expense_items = ["Housing/Rent", "Utilities", "Groceries", "Transportation",
                        "Insurance", "Healthcare", "Debt Payments", "Entertainment",
                        "Personal Care", "Other", "TOTAL EXPENSES"]
        y -= 0.7*inch
        for item in expense_items:
            c.setFillColor(palette["primary"])
            c.setFont("Helvetica", 10)
            c.drawString(0.6*inch, y, item)
            c.setStrokeColor(palette["light"])
            c.line(2.2*inch, y - 0.05*inch, 3.7*inch, y - 0.05*inch)
            y -= 0.35*inch

        # Right side - Summary and Notes
        c.setFillColor(palette["secondary"])
        c.rect(4.2*inch, height - 2.1*inch, 3.3*inch, 0.3*inch, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(4.3*inch, height - 2*inch, "SUMMARY")

        summary_items = [
            ("Total Income:", "_________"),
            ("Total Expenses:", "_________"),
            ("Remaining:", "_________"),
            ("Savings Goal:", "_________"),
            ("Actual Saved:", "_________"),
        ]

        y = height - 2.5*inch
        for label, value in summary_items:
            c.setFillColor(palette["primary"])
            c.setFont("Helvetica-Bold" if "Total" in label or "Remaining" in label else "Helvetica", 10)
            c.drawString(4.3*inch, y, label)
            c.setStrokeColor(palette["light"])
            c.line(5.8*inch, y - 0.05*inch, 7.4*inch, y - 0.05*inch)
            y -= 0.4*inch

        # Notes section
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 11)
        c.drawString(4.3*inch, y - 0.3*inch, "NOTES & ADJUSTMENTS:")

        y -= 0.7*inch
        for i in range(6):
            c.setStrokeColor(palette["light"])
            c.line(4.3*inch, y, 7.4*inch, y)
            y -= 0.35*inch

        # Footer
        c.setFillColor(palette["secondary"])
        c.setFont("Helvetica-Oblique", 8)
        c.drawCentredString(width/2, 0.5*inch, "Ultimate Life Organization Bundle | www.lifeorgbundle.com")

        c.save()

    # ==================== REMAINING CATEGORIES (abbreviated for space) ====================

    def generate_bill_trackers(self):
        """Generate 20+ bill tracker templates"""
        folder = os.path.join(PRODUCTS_DIR, "bill-trackers")
        templates = [
            ("bill-monthly", "Monthly Bill Tracker", "All bills at a glance"),
            ("bill-payment", "Bill Payment Schedule", "Due dates and amounts"),
            ("bill-yearly", "Yearly Bill Overview", "Annual payments"),
            ("bill-checklist", "Bill Payment Checklist", "Mark as paid"),
            ("bill-calendar", "Bill Calendar", "Visual due dates"),
            ("bill-utilities", "Utilities Bill Tracker", "Electric, gas, water"),
            ("bill-subscription", "Subscription Bills", "Recurring charges"),
            ("bill-credit", "Credit Card Tracker", "Card payments"),
            ("bill-loan", "Loan Payment Tracker", "Debt payments"),
            ("bill-auto", "Auto-Pay Manager", "Automated payments"),
            ("bill-insurance", "Insurance Payments", "Coverage premiums"),
            ("bill-medical", "Medical Bill Tracker", "Healthcare costs"),
            ("bill-phone", "Phone & Internet Bills", "Communication"),
            ("bill-housing", "Housing Bill Summary", "Rent/mortgage related"),
            ("bill-quarterly", "Quarterly Bill Review", "3-month tracking"),
            ("bill-comparison", "Bill Comparison Sheet", "Cost changes"),
            ("bill-reduction", "Bill Reduction Planner", "Lowering costs"),
            ("bill-emergency", "Emergency Bill Fund", "Unexpected bills"),
            ("bill-household", "Household Bills Master", "All home bills"),
            ("bill-simple", "Simple Bill Log", "Basic tracking"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "bill")
            self.count += 1

    def generate_savings_challenges(self):
        """Generate 25+ savings challenge templates"""
        folder = os.path.join(PRODUCTS_DIR, "savings-challenges")
        templates = [
            ("save-52week", "52-Week Savings Challenge", "Save weekly amounts"),
            ("save-26week", "26-Week Savings Sprint", "Bi-weekly challenge"),
            ("save-100day", "100-Day Savings Challenge", "Daily deposits"),
            ("save-365day", "365-Day Penny Challenge", "Daily penny increases"),
            ("save-500", "$500 Savings Goal", "Quick savings target"),
            ("save-1000", "$1000 Savings Goal", "Medium savings goal"),
            ("save-5000", "$5000 Savings Goal", "Major savings target"),
            ("save-10000", "$10,000 Savings Goal", "Big savings challenge"),
            ("save-emergency", "Emergency Fund Builder", "3-6 month expenses"),
            ("save-vacation", "Vacation Savings Fund", "Trip money goal"),
            ("save-christmas", "Christmas Savings", "Holiday fund"),
            ("save-birthday", "Birthday Fund Saver", "Celebration money"),
            ("save-nospend", "No-Spend Challenge", "Reduce spending days"),
            ("save-spare", "Spare Change Saver", "Round-up savings"),
            ("save-envelope", "Envelope Savings", "Cash saving method"),
            ("save-weather", "Weather Wednesday", "Save by temperature"),
            ("save-reverse", "Reverse 52-Week", "Start high, go low"),
            ("save-biweekly", "Bi-Weekly Saver", "Paycheck savings"),
            ("save-monthly", "Monthly Savings Goal", "Fixed monthly amount"),
            ("save-percentage", "Percentage Saver", "Save % of income"),
            ("save-reward", "Reward Savings", "Save for treats"),
            ("save-goal", "Custom Goal Saver", "Your own target"),
            ("save-family", "Family Savings Goal", "Group challenge"),
            ("save-kids", "Kids Savings Tracker", "Teaching saving"),
            ("save-simple", "Simple Savings Log", "Basic tracking"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "savings")
            self.count += 1

    def generate_meal_planners(self):
        """Generate 35+ meal planner templates"""
        folder = os.path.join(PRODUCTS_DIR, "meal-planners")
        templates = [
            ("meal-weekly", "Weekly Meal Planner", "7-day meal planning"),
            ("meal-monthly", "Monthly Meal Calendar", "30-day overview"),
            ("meal-grocery", "Grocery List Template", "Shopping list"),
            ("meal-recipe", "Recipe Card Template", "Save your recipes"),
            ("meal-prep", "Meal Prep Planner", "Batch cooking"),
            ("meal-budget", "Budget Meal Planner", "Affordable eating"),
            ("meal-healthy", "Healthy Eating Planner", "Nutritious meals"),
            ("meal-family", "Family Meal Planner", "Feeding everyone"),
            ("meal-dinner", "Dinner Planning Sheet", "Evening meals"),
            ("meal-breakfast", "Breakfast Planner", "Morning meals"),
            ("meal-lunch", "Lunch Planning Sheet", "Midday meals"),
            ("meal-snack", "Snack Planning", "Between meals"),
            ("meal-inventory", "Pantry Inventory", "What you have"),
            ("meal-freezer", "Freezer Inventory", "Frozen foods"),
            ("meal-fridge", "Fridge Inventory", "Fresh foods"),
            ("meal-rotation", "Meal Rotation Plan", "Regular favorites"),
            ("meal-theme", "Theme Night Planner", "Taco Tuesday, etc"),
            ("meal-diet", "Diet-Specific Planner", "Special diets"),
            ("meal-calorie", "Calorie Tracking Meals", "Nutrition focus"),
            ("meal-macro", "Macro Meal Planner", "Protein/carbs/fat"),
            ("meal-vegan", "Vegan Meal Planner", "Plant-based"),
            ("meal-keto", "Keto Meal Planner", "Low-carb meals"),
            ("meal-glutenfree", "Gluten-Free Planner", "GF meals"),
            ("meal-allergies", "Allergy-Friendly Meals", "Safe eating"),
            ("meal-kids", "Kids Meal Planner", "Picky eater help"),
            ("meal-entertaining", "Party Menu Planner", "Hosting meals"),
            ("meal-holiday", "Holiday Meal Planner", "Celebration menus"),
            ("meal-bbq", "BBQ Planning Sheet", "Grill sessions"),
            ("meal-instant", "Instant Pot Planner", "Pressure cooking"),
            ("meal-slowcooker", "Slow Cooker Planner", "Crockpot meals"),
            ("meal-airfryer", "Air Fryer Planner", "Quick cooking"),
            ("meal-1week", "One Week at a Time", "Simple weekly"),
            ("meal-2week", "Two-Week Planner", "Bi-weekly planning"),
            ("meal-quick", "Quick Meals List", "30-min or less"),
            ("meal-simple", "Simple Meal Log", "Basic tracking"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "meal")
            self.count += 1

    def generate_fitness_trackers(self):
        """Generate 30+ fitness tracker templates"""
        folder = os.path.join(PRODUCTS_DIR, "fitness-trackers")
        templates = [
            ("fit-workout", "Workout Log Template", "Exercise tracking"),
            ("fit-weekly", "Weekly Workout Planner", "7-day fitness"),
            ("fit-monthly", "Monthly Fitness Calendar", "30-day overview"),
            ("fit-weight", "Weight Tracking Log", "Scale progress"),
            ("fit-measurements", "Body Measurements", "Inches tracking"),
            ("fit-progress", "Progress Photo Log", "Visual progress"),
            ("fit-cardio", "Cardio Workout Log", "Heart-pumping exercise"),
            ("fit-strength", "Strength Training Log", "Lifting tracker"),
            ("fit-running", "Running Log", "Miles and pace"),
            ("fit-walking", "Walking Tracker", "Steps and distance"),
            ("fit-yoga", "Yoga Practice Log", "Flexibility tracking"),
            ("fit-hiit", "HIIT Workout Tracker", "Interval training"),
            ("fit-crossfit", "CrossFit WOD Log", "WOD tracking"),
            ("fit-swimming", "Swimming Log", "Laps and time"),
            ("fit-cycling", "Cycling Tracker", "Bike workouts"),
            ("fit-gym", "Gym Session Log", "Gym visits"),
            ("fit-home", "Home Workout Log", "At-home fitness"),
            ("fit-steps", "Daily Steps Tracker", "10K goal"),
            ("fit-water", "Water Intake Log", "Hydration tracking"),
            ("fit-sleep", "Sleep Quality Log", "Rest tracking"),
            ("fit-calories", "Calories Burned Log", "Energy output"),
            ("fit-heart", "Heart Rate Log", "BPM tracking"),
            ("fit-challenge", "30-Day Fitness Challenge", "Monthly challenge"),
            ("fit-goal", "Fitness Goal Tracker", "Your targets"),
            ("fit-personal", "Personal Best Log", "PR tracking"),
            ("fit-class", "Fitness Class Log", "Group workouts"),
            ("fit-trainer", "Personal Trainer Log", "PT sessions"),
            ("fit-recovery", "Recovery Day Log", "Rest tracking"),
            ("fit-stretch", "Stretching Log", "Flexibility work"),
            ("fit-simple", "Simple Fitness Log", "Basic tracking"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "fitness")
            self.count += 1

    def generate_habit_trackers(self):
        """Generate 40+ habit tracker templates"""
        folder = os.path.join(PRODUCTS_DIR, "habit-trackers")
        templates = [
            ("habit-monthly", "Monthly Habit Tracker", "30-day grid"),
            ("habit-weekly", "Weekly Habit Tracker", "7-day focus"),
            ("habit-daily", "Daily Habit Checklist", "Daily tracking"),
            ("habit-yearly", "Yearly Habit Overview", "365 days"),
            ("habit-mini", "Mini Habit Tracker", "Small habits"),
            ("habit-mega", "Mega Habit Tracker", "Many habits"),
            ("habit-morning", "Morning Routine Tracker", "AM habits"),
            ("habit-evening", "Evening Routine Tracker", "PM habits"),
            ("habit-health", "Health Habit Tracker", "Wellness habits"),
            ("habit-fitness", "Fitness Habit Tracker", "Exercise habits"),
            ("habit-productivity", "Productivity Habits", "Work habits"),
            ("habit-mindfulness", "Mindfulness Tracker", "Mental habits"),
            ("habit-water", "Water Drinking Tracker", "8 glasses"),
            ("habit-sleep", "Sleep Habit Tracker", "Bedtime tracking"),
            ("habit-reading", "Reading Habit Tracker", "Daily reading"),
            ("habit-meditation", "Meditation Tracker", "Daily practice"),
            ("habit-gratitude", "Gratitude Habit", "Daily thanks"),
            ("habit-exercise", "Exercise Habit Log", "Daily movement"),
            ("habit-skincare", "Skincare Routine", "AM/PM care"),
            ("habit-vitamins", "Vitamin Tracker", "Daily supplements"),
            ("habit-medication", "Medication Tracker", "Daily meds"),
            ("habit-cleaning", "Cleaning Habit Tracker", "Home care"),
            ("habit-budget", "Budget Habit Tracker", "Money habits"),
            ("habit-social", "Social Habit Tracker", "Connection habits"),
            ("habit-learning", "Learning Habit", "Daily study"),
            ("habit-creative", "Creative Habit", "Daily creation"),
            ("habit-writing", "Writing Habit", "Daily words"),
            ("habit-journaling", "Journaling Tracker", "Daily entries"),
            ("habit-streak", "Habit Streak Counter", "Don't break chain"),
            ("habit-points", "Habit Points System", "Gamified tracking"),
            ("habit-stacking", "Habit Stacking Sheet", "Linked habits"),
            ("habit-keystone", "Keystone Habit Focus", "Core habits"),
            ("habit-bad", "Bad Habit Breaker", "Quit tracking"),
            ("habit-replacement", "Habit Replacement", "Swap habits"),
            ("habit-cue", "Habit Cue Tracker", "Trigger awareness"),
            ("habit-reward", "Habit Reward Log", "Celebration tracking"),
            ("habit-21day", "21-Day Habit Builder", "3-week challenge"),
            ("habit-66day", "66-Day Habit Former", "Full habit formation"),
            ("habit-simple", "Simple Habit Grid", "Basic tracking"),
            ("habit-colorful", "Colorful Habit Tracker", "Fun design"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "habit")
            self.count += 1

    def generate_goal_setting(self):
        """Generate 35+ goal setting templates"""
        folder = os.path.join(PRODUCTS_DIR, "goal-setting")
        templates = [
            ("goal-smart", "SMART Goals Worksheet", "Specific, Measurable goals"),
            ("goal-yearly", "Yearly Goals Planner", "Annual objectives"),
            ("goal-quarterly", "Quarterly Goals Sheet", "90-day goals"),
            ("goal-monthly", "Monthly Goal Setter", "30-day targets"),
            ("goal-weekly", "Weekly Goal Planner", "7-day goals"),
            ("goal-daily", "Daily Goal Sheet", "Today's targets"),
            ("goal-vision", "Vision Board Template", "Dream visualization"),
            ("goal-life", "Life Goals Planner", "Big picture"),
            ("goal-career", "Career Goals Sheet", "Professional growth"),
            ("goal-financial", "Financial Goal Setter", "Money goals"),
            ("goal-health", "Health Goals Planner", "Wellness targets"),
            ("goal-fitness", "Fitness Goal Sheet", "Exercise goals"),
            ("goal-relationship", "Relationship Goals", "Connection goals"),
            ("goal-personal", "Personal Growth Goals", "Self-improvement"),
            ("goal-education", "Education Goals", "Learning targets"),
            ("goal-creative", "Creative Goals Sheet", "Artistic pursuits"),
            ("goal-travel", "Travel Goals Planner", "Adventure goals"),
            ("goal-home", "Home Goals Sheet", "House projects"),
            ("goal-family", "Family Goals Planner", "Together goals"),
            ("goal-spiritual", "Spiritual Goals", "Inner growth"),
            ("goal-breakdown", "Goal Breakdown Sheet", "Steps to success"),
            ("goal-action", "Goal Action Plan", "Implementation steps"),
            ("goal-milestone", "Goal Milestones", "Progress markers"),
            ("goal-progress", "Goal Progress Tracker", "Track advancement"),
            ("goal-review", "Goal Review Sheet", "Assess progress"),
            ("goal-obstacles", "Obstacle Planning", "Anticipate challenges"),
            ("goal-accountability", "Accountability Sheet", "Stay on track"),
            ("goal-reward", "Goal Reward Planner", "Celebrate wins"),
            ("goal-motivation", "Motivation Tracker", "Stay inspired"),
            ("goal-affirmation", "Goal Affirmations", "Positive statements"),
            ("goal-wheel", "Life Wheel Assessment", "Balance check"),
            ("goal-priority", "Goal Priority Matrix", "What matters most"),
            ("goal-timeline", "Goal Timeline Planner", "When to achieve"),
            ("goal-bucket", "Bucket List Planner", "Life experiences"),
            ("goal-simple", "Simple Goal Sheet", "Basic goal setting"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "goal")
            self.count += 1

    def generate_todo_lists(self):
        """Generate 25+ to-do list templates"""
        folder = os.path.join(PRODUCTS_DIR, "todo-lists")
        templates = [
            ("todo-daily", "Daily To-Do List", "Today's tasks"),
            ("todo-weekly", "Weekly To-Do List", "This week's tasks"),
            ("todo-monthly", "Monthly To-Do List", "This month's tasks"),
            ("todo-priority", "Priority To-Do List", "Ranked by importance"),
            ("todo-simple", "Simple To-Do List", "Basic checklist"),
            ("todo-detailed", "Detailed Task List", "With notes space"),
            ("todo-timed", "Timed To-Do List", "With time estimates"),
            ("todo-category", "Category To-Do List", "Grouped by type"),
            ("todo-project", "Project Task List", "Project specific"),
            ("todo-work", "Work To-Do List", "Professional tasks"),
            ("todo-home", "Home To-Do List", "Household tasks"),
            ("todo-errands", "Errands List", "Out and about"),
            ("todo-calls", "Calls To-Do List", "Phone calls to make"),
            ("todo-email", "Email To-Do List", "Messages to send"),
            ("todo-shopping", "Shopping To-Do", "Things to buy"),
            ("todo-braindump", "Brain Dump Sheet", "Get it all out"),
            ("todo-master", "Master Task List", "Everything in one place"),
            ("todo-eisenhower", "Eisenhower Matrix", "Urgent vs Important"),
            ("todo-abc", "ABC Priority Method", "A, B, C ranking"),
            ("todo-ivy", "Ivy Lee Method", "Top 6 tasks"),
            ("todo-mit", "Most Important Tasks", "Top 3 daily"),
            ("todo-pomodoro", "Pomodoro Task List", "25-min blocks"),
            ("todo-gtd", "GTD Capture Sheet", "Getting Things Done"),
            ("todo-kanban", "Kanban To-Do", "To Do/Doing/Done"),
            ("todo-colorful", "Colorful To-Do List", "Fun design"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "todo")
            self.count += 1

    def generate_cleaning_schedules(self):
        """Generate 30+ cleaning schedule templates"""
        folder = os.path.join(PRODUCTS_DIR, "cleaning-schedules")
        templates = [
            ("clean-daily", "Daily Cleaning Checklist", "Everyday tasks"),
            ("clean-weekly", "Weekly Cleaning Schedule", "7-day plan"),
            ("clean-monthly", "Monthly Cleaning Tasks", "Monthly deep clean"),
            ("clean-yearly", "Yearly Cleaning Calendar", "Annual tasks"),
            ("clean-room", "Room-by-Room Checklist", "Each room detailed"),
            ("clean-kitchen", "Kitchen Cleaning List", "Kitchen specific"),
            ("clean-bathroom", "Bathroom Cleaning List", "Bathroom specific"),
            ("clean-bedroom", "Bedroom Cleaning List", "Bedroom specific"),
            ("clean-living", "Living Room Checklist", "Living area"),
            ("clean-office", "Home Office Cleaning", "Workspace"),
            ("clean-laundry", "Laundry Schedule", "Washing routine"),
            ("clean-declutter", "Declutter Checklist", "Remove clutter"),
            ("clean-deep", "Deep Cleaning List", "Thorough clean"),
            ("clean-spring", "Spring Cleaning List", "Seasonal clean"),
            ("clean-fall", "Fall Cleaning Checklist", "Autumn prep"),
            ("clean-movein", "Move-In Cleaning List", "New home clean"),
            ("clean-moveout", "Move-Out Cleaning List", "Leaving clean"),
            ("clean-guest", "Guest Prep Checklist", "Company coming"),
            ("clean-holiday", "Holiday Cleaning List", "Celebration prep"),
            ("clean-quick", "Quick Clean Checklist", "Speed cleaning"),
            ("clean-zone", "Zone Cleaning Schedule", "Area by area"),
            ("clean-rotation", "Cleaning Rotation", "Rotating tasks"),
            ("clean-family", "Family Chore Chart", "Everyone helps"),
            ("clean-kids", "Kids Cleaning Tasks", "Age-appropriate"),
            ("clean-supplies", "Cleaning Supplies List", "What you need"),
            ("clean-natural", "Natural Cleaning List", "Eco-friendly"),
            ("clean-pet", "Pet Owner Cleaning", "Fur and more"),
            ("clean-allergen", "Allergen Cleaning", "Reduce allergens"),
            ("clean-minimal", "Minimal Cleaning List", "Just essentials"),
            ("clean-detailed", "Detailed Clean Master", "Everything covered"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "cleaning")
            self.count += 1

    def generate_home_management(self):
        """Generate 25+ home management templates"""
        folder = os.path.join(PRODUCTS_DIR, "home-management")
        templates = [
            ("home-maintenance", "Home Maintenance Log", "Regular upkeep"),
            ("home-inventory", "Home Inventory List", "What you own"),
            ("home-contacts", "Home Service Contacts", "Important numbers"),
            ("home-warranty", "Warranty Tracker", "Product warranties"),
            ("home-appliance", "Appliance Log", "Maintenance dates"),
            ("home-emergency", "Emergency Info Sheet", "Critical info"),
            ("home-password", "Password Tracker", "Secure passwords"),
            ("home-subscription", "Subscription Manager", "Recurring services"),
            ("home-vehicle", "Vehicle Maintenance", "Car care log"),
            ("home-garden", "Garden Planner", "Outdoor care"),
            ("home-pet", "Pet Care Log", "Pet information"),
            ("home-medical", "Family Medical Info", "Health records"),
            ("home-insurance", "Insurance Information", "Policy details"),
            ("home-utility", "Utility Account Info", "Service details"),
            ("home-project", "Home Project Planner", "Improvement projects"),
            ("home-renovation", "Renovation Tracker", "Major updates"),
            ("home-moving", "Moving Checklist", "Relocation tasks"),
            ("home-storage", "Storage Inventory", "What's stored where"),
            ("home-seasonal", "Seasonal Home Tasks", "Quarterly maintenance"),
            ("home-safety", "Home Safety Check", "Security tasks"),
            ("home-energy", "Energy Usage Log", "Utility tracking"),
            ("home-repair", "Repair Request Log", "Fix-it tracking"),
            ("home-contractor", "Contractor Info", "Service providers"),
            ("home-improvement", "Home Improvement List", "Wish list"),
            ("home-binder", "Home Management Hub", "Central information"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "home")
            self.count += 1

    def generate_travel_planners(self):
        """Generate 20+ travel planner templates"""
        folder = os.path.join(PRODUCTS_DIR, "travel-planners")
        templates = [
            ("travel-packing", "Packing Checklist", "Don't forget anything"),
            ("travel-itinerary", "Travel Itinerary", "Day-by-day plan"),
            ("travel-budget", "Trip Budget Planner", "Vacation spending"),
            ("travel-research", "Destination Research", "Trip planning"),
            ("travel-reservations", "Reservation Tracker", "Bookings list"),
            ("travel-flight", "Flight Information", "Air travel details"),
            ("travel-hotel", "Hotel Information", "Accommodation details"),
            ("travel-car", "Car Rental Info", "Vehicle details"),
            ("travel-documents", "Travel Documents Check", "Passport, etc"),
            ("travel-journal", "Travel Journal Pages", "Trip memories"),
            ("travel-photo", "Photo Log Template", "Picture documentation"),
            ("travel-souvenirs", "Souvenir Tracker", "Gift buying"),
            ("travel-food", "Food & Restaurant Log", "Where to eat"),
            ("travel-activities", "Activities Planner", "Things to do"),
            ("travel-contacts", "Travel Contacts", "Important numbers"),
            ("travel-emergency", "Emergency Info Card", "Critical info"),
            ("travel-roadtrip", "Road Trip Planner", "Driving vacation"),
            ("travel-camping", "Camping Checklist", "Outdoor trip"),
            ("travel-beach", "Beach Trip Packing", "Sun and sand"),
            ("travel-international", "International Travel", "Abroad checklist"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "travel")
            self.count += 1

    def generate_self_care(self):
        """Generate 25+ self-care templates"""
        folder = os.path.join(PRODUCTS_DIR, "self-care")
        templates = [
            ("care-mood", "Mood Tracker", "Emotional awareness"),
            ("care-gratitude", "Gratitude Journal", "Daily thankfulness"),
            ("care-affirmation", "Daily Affirmations", "Positive statements"),
            ("care-reflection", "Self-Reflection Sheet", "Inner exploration"),
            ("care-journal", "Journal Prompts", "Writing inspiration"),
            ("care-anxiety", "Anxiety Tracker", "Worry management"),
            ("care-stress", "Stress Log", "Stress awareness"),
            ("care-sleep", "Sleep Journal", "Rest quality"),
            ("care-meditation", "Meditation Log", "Practice tracking"),
            ("care-therapy", "Therapy Session Notes", "Session tracking"),
            ("care-selfcare", "Self-Care Checklist", "Care activities"),
            ("care-boundaries", "Boundary Setting Sheet", "Healthy limits"),
            ("care-triggers", "Trigger Awareness Log", "Know your triggers"),
            ("care-coping", "Coping Strategies", "Healthy responses"),
            ("care-goals", "Wellness Goals", "Self-improvement"),
            ("care-energy", "Energy Level Tracker", "Daily energy"),
            ("care-social", "Social Battery Log", "Introvert/extrovert"),
            ("care-period", "Period Tracker", "Menstrual cycle"),
            ("care-pregnancy", "Pregnancy Journal", "Expecting log"),
            ("care-postpartum", "Postpartum Check-In", "New parent care"),
            ("care-skincare", "Skincare Routine", "Beauty regimen"),
            ("care-self-love", "Self-Love Prompts", "Self-appreciation"),
            ("care-mental", "Mental Health Check", "Wellness assessment"),
            ("care-routine", "Self-Care Routine", "Daily rituals"),
            ("care-simple", "Simple Wellness Log", "Basic tracking"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "selfcare")
            self.count += 1

    def generate_reading_logs(self):
        """Generate 15+ reading log templates"""
        folder = os.path.join(PRODUCTS_DIR, "reading-logs")
        templates = [
            ("read-log", "Reading Log", "Books you've read"),
            ("read-tracker", "Book Tracker", "Reading progress"),
            ("read-challenge", "Reading Challenge", "Annual book goal"),
            ("read-list", "To-Read List", "Books to read"),
            ("read-review", "Book Review Template", "Your thoughts"),
            ("read-notes", "Reading Notes", "Key takeaways"),
            ("read-quotes", "Favorite Quotes Log", "Memorable passages"),
            ("read-monthly", "Monthly Reading Log", "30-day tracking"),
            ("read-yearly", "Yearly Reading Goals", "Annual reading"),
            ("read-genre", "Genre Tracker", "Reading variety"),
            ("read-series", "Book Series Tracker", "Series completion"),
            ("read-library", "Library Tracker", "Borrowed books"),
            ("read-audiobook", "Audiobook Log", "Listening tracker"),
            ("read-club", "Book Club Notes", "Discussion prep"),
            ("read-kids", "Kids Reading Log", "Children's reading"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "reading")
            self.count += 1

    def generate_project_planners(self):
        """Generate 25+ project planner templates"""
        folder = os.path.join(PRODUCTS_DIR, "project-planners")
        templates = [
            ("proj-overview", "Project Overview", "Big picture view"),
            ("proj-timeline", "Project Timeline", "Milestone schedule"),
            ("proj-tasks", "Project Task List", "All tasks"),
            ("proj-breakdown", "Work Breakdown", "Task hierarchy"),
            ("proj-gantt", "Gantt-Style Chart", "Visual timeline"),
            ("proj-milestone", "Milestone Tracker", "Key achievements"),
            ("proj-budget", "Project Budget", "Cost tracking"),
            ("proj-resources", "Resource Planner", "What you need"),
            ("proj-team", "Team Assignment Sheet", "Who does what"),
            ("proj-meeting", "Project Meeting Notes", "Discussion log"),
            ("proj-status", "Status Update Template", "Progress report"),
            ("proj-risk", "Risk Assessment", "Potential issues"),
            ("proj-scope", "Scope Document", "What's included"),
            ("proj-stakeholder", "Stakeholder List", "Key people"),
            ("proj-communication", "Communication Plan", "How to inform"),
            ("proj-kickoff", "Kickoff Checklist", "Starting right"),
            ("proj-closeout", "Project Closeout", "Finishing up"),
            ("proj-lessons", "Lessons Learned", "What we learned"),
            ("proj-simple", "Simple Project Sheet", "Basic planning"),
            ("proj-home", "Home Project Planner", "House projects"),
            ("proj-event", "Event Planning Sheet", "Party/event"),
            ("proj-wedding", "Wedding Planning", "Big day tasks"),
            ("proj-creative", "Creative Project", "Artistic work"),
            ("proj-business", "Business Project", "Work initiatives"),
            ("proj-personal", "Personal Project", "Individual goals"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "project")
            self.count += 1

    def generate_student_planners(self):
        """Generate 30+ student planner templates"""
        folder = os.path.join(PRODUCTS_DIR, "student-planners")
        templates = [
            ("student-daily", "Student Daily Planner", "Daily schedule"),
            ("student-weekly", "Student Weekly Planner", "Week overview"),
            ("student-monthly", "Student Monthly Calendar", "Month view"),
            ("student-semester", "Semester Planner", "Term overview"),
            ("student-assignment", "Assignment Tracker", "Homework log"),
            ("student-exam", "Exam Schedule", "Test dates"),
            ("student-study", "Study Schedule", "Study blocks"),
            ("student-class", "Class Schedule", "Course times"),
            ("student-notes", "Lecture Notes Template", "Class notes"),
            ("student-cornell", "Cornell Notes", "Note-taking method"),
            ("student-project", "School Project Planner", "Assignment planning"),
            ("student-essay", "Essay Planning Sheet", "Writing organization"),
            ("student-research", "Research Paper Planner", "Academic writing"),
            ("student-reading", "Reading Assignment Log", "Required reading"),
            ("student-grade", "Grade Tracker", "Academic progress"),
            ("student-gpa", "GPA Calculator Sheet", "Grade point average"),
            ("student-goal", "Academic Goals", "School objectives"),
            ("student-extracurricular", "Activities Tracker", "Beyond class"),
            ("student-college", "College Application Tracker", "Applications"),
            ("student-scholarship", "Scholarship Tracker", "Financial aid"),
            ("student-budget", "Student Budget", "School finances"),
            ("student-textbook", "Textbook Tracker", "Required books"),
            ("student-group", "Group Project Planner", "Team assignments"),
            ("student-presentation", "Presentation Planner", "Speaking prep"),
            ("student-lab", "Lab Report Template", "Science class"),
            ("student-language", "Language Learning Log", "Foreign language"),
            ("student-math", "Math Practice Log", "Problem sets"),
            ("student-flashcard", "Flashcard Tracker", "Study cards"),
            ("student-tutor", "Tutoring Session Log", "Extra help"),
            ("student-simple", "Simple Student Planner", "Basic school tracking"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "student")
            self.count += 1

    def generate_family_organizers(self):
        """Generate 25+ family organizer templates"""
        folder = os.path.join(PRODUCTS_DIR, "family-organizers")
        templates = [
            ("family-calendar", "Family Calendar", "Everyone's schedule"),
            ("family-chores", "Chore Chart", "Household responsibilities"),
            ("family-meal", "Family Meal Planner", "Feeding everyone"),
            ("family-budget", "Family Budget Sheet", "Household finances"),
            ("family-activity", "Activity Calendar", "Kids' activities"),
            ("family-carpool", "Carpool Schedule", "Driving rotation"),
            ("family-medical", "Family Medical Info", "Health records"),
            ("family-emergency", "Emergency Contacts", "Important numbers"),
            ("family-routine", "Daily Routine Chart", "Family schedule"),
            ("family-morning", "Morning Routine", "Getting ready"),
            ("family-evening", "Evening Routine", "Winding down"),
            ("family-babysitter", "Babysitter Info Sheet", "Caregiver details"),
            ("family-school", "School Information", "Education details"),
            ("family-vacation", "Family Vacation Planner", "Trip planning"),
            ("family-birthday", "Birthday Tracker", "Family celebrations"),
            ("family-gift", "Gift Tracker", "Present buying"),
            ("family-allowance", "Allowance Tracker", "Kids' money"),
            ("family-screen", "Screen Time Log", "Device usage"),
            ("family-reading", "Family Reading Log", "Reading together"),
            ("family-goals", "Family Goals", "Together objectives"),
            ("family-meeting", "Family Meeting Notes", "Discussion log"),
            ("family-gratitude", "Family Gratitude", "Thankful together"),
            ("family-traditions", "Family Traditions Log", "Special activities"),
            ("family-pet", "Pet Care Schedule", "Animal care"),
            ("family-simple", "Simple Family Organizer", "Basic tracking"),
        ]

        for template_id, title, subtitle in templates:
            self.create_generic_template(folder, template_id, title, subtitle, "family")
            self.count += 1

    def create_generic_template(self, folder, template_id, title, subtitle, category):
        """Create a generic template for various categories"""
        filepath = os.path.join(folder, f"{template_id}.pdf")
        c = canvas.Canvas(filepath, pagesize=letter)
        width, height = letter
        palette = get_random_palette()

        self.create_header(c, width, height, title, subtitle, palette)

        # Category-specific content
        y_pos = height - 1.8*inch

        # Date/Period field
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 11)
        c.drawString(0.5*inch, y_pos, "Date/Period: ____________________")

        y_pos -= 0.5*inch

        # Main content area with lines or grid
        if category in ["habit", "savings", "fitness"]:
            # Grid layout for trackers
            c.setFont("Helvetica-Bold", 12)
            c.drawString(0.5*inch, y_pos, "TRACKING GRID")
            y_pos -= 0.4*inch

            # Create grid
            cols = 10
            rows = 6
            cell_size = 0.5*inch
            for i in range(rows + 1):
                c.setStrokeColor(palette["secondary"])
                c.line(0.5*inch, y_pos - i*cell_size, 0.5*inch + cols*cell_size, y_pos - i*cell_size)
            for j in range(cols + 1):
                c.line(0.5*inch + j*cell_size, y_pos, 0.5*inch + j*cell_size, y_pos - rows*cell_size)

            y_pos -= rows*cell_size + 0.5*inch

        else:
            # List layout
            c.setFont("Helvetica-Bold", 12)
            c.drawString(0.5*inch, y_pos, "ITEMS / TASKS")
            y_pos -= 0.4*inch

            for i in range(12):
                c.setStrokeColor(palette["secondary"])
                c.rect(0.5*inch, y_pos - 0.12*inch, 0.15*inch, 0.15*inch)
                c.setStrokeColor(palette["light"])
                c.line(0.75*inch, y_pos - 0.05*inch, 4*inch, y_pos - 0.05*inch)
                y_pos -= 0.35*inch

        # Notes section on right side
        c.setFillColor(palette["primary"])
        c.setFont("Helvetica-Bold", 12)
        c.drawString(4.5*inch, height - 2.3*inch, "NOTES")

        notes_y = height - 2.7*inch
        for i in range(15):
            c.setStrokeColor(palette["light"])
            c.line(4.5*inch, notes_y, 7.5*inch, notes_y)
            notes_y -= 0.35*inch

        # Summary/Totals section at bottom
        c.setFillColor(palette["accent"])
        c.rect(0.5*inch, 1*inch, width - 1*inch, 0.3*inch, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(0.6*inch, 1.1*inch, "SUMMARY / TOTALS:")
        c.setStrokeColor(palette["light"])
        c.line(2.3*inch, 1.08*inch, 7.4*inch, 1.08*inch)

        # Footer
        c.setFillColor(palette["secondary"])
        c.setFont("Helvetica-Oblique", 8)
        c.drawCentredString(width/2, 0.5*inch, "Ultimate Life Organization Bundle | www.lifeorgbundle.com")

        c.save()

    def generate_all(self):
        """Generate all templates"""
        print("Starting template generation...")
        print("=" * 50)

        generators = [
            ("Daily Planners", self.generate_daily_planners),
            ("Weekly Planners", self.generate_weekly_planners),
            ("Monthly Planners", self.generate_monthly_planners),
            ("Yearly Planners", self.generate_yearly_planners),
            ("Budget Trackers", self.generate_budget_trackers),
            ("Bill Trackers", self.generate_bill_trackers),
            ("Savings Challenges", self.generate_savings_challenges),
            ("Meal Planners", self.generate_meal_planners),
            ("Fitness Trackers", self.generate_fitness_trackers),
            ("Habit Trackers", self.generate_habit_trackers),
            ("Goal Setting", self.generate_goal_setting),
            ("To-Do Lists", self.generate_todo_lists),
            ("Cleaning Schedules", self.generate_cleaning_schedules),
            ("Home Management", self.generate_home_management),
            ("Travel Planners", self.generate_travel_planners),
            ("Self-Care", self.generate_self_care),
            ("Reading Logs", self.generate_reading_logs),
            ("Project Planners", self.generate_project_planners),
            ("Student Planners", self.generate_student_planners),
            ("Family Organizers", self.generate_family_organizers),
        ]

        for name, generator in generators:
            before = self.count
            generator()
            after = self.count
            print(f"  {name}: {after - before} templates")

        print("=" * 50)
        print(f"TOTAL TEMPLATES GENERATED: {self.count}")
        return self.count


if __name__ == "__main__":
    generator = TemplateGenerator()
    total = generator.generate_all()
    print(f"\nSuccessfully created {total} PDF templates!")
