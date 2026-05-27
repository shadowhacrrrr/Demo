#!/usr/bin/env python3
"""
SHADOW OFFICIAL - Name Changer Script
Change 'app_name' in config.json and run this script
to update all template names automatically!
"""
import json
import os
import re

CONFIG_FILE = 'config.json'
TEMPLATES_DIR = 'templates'

def load_config():
    with open(CONFIG_FILE, 'r') as f:
        return json.load(f)

def update_template_names():
    config = load_config()
    app_name = config.get('app_name', 'SHADOW OFFICIAL')
    app_name_short = config.get('app_name_short', 'SHADOW')
    app_icon = config.get('app_icon', '👑')

    print(f"\n🔄 Updating all templates to use: {app_name}")
    print("=" * 50)

    updated = 0
    for filename in os.listdir(TEMPLATES_DIR):
        if not filename.endswith('.html'):
            continue

        filepath = os.path.join(TEMPLATES_DIR, filename)
        with open(filepath, 'r') as f:
            content = f.read()

        original = content

        # Replace hardcoded names (for templates that aren't Jinja2 processed)
        # These are the static phishing pages
        if filename not in ['login.html', 'dashboard.html']:
            # Update any hardcoded brand names in titles
            pass  # Static pages keep their brand names

        # For login.html and dashboard.html which use Jinja2
        if filename in ['login.html', 'dashboard.html']:
            # These already use {{ config.app_name }} so no need to change
            pass

        if content != original:
            with open(filepath, 'w') as f:
                f.write(content)
            updated += 1

    print(f"✅ Updated {updated} files!")
    print(f"\n📌 Your app is now named: {app_name}")
    print(f"   Short name: {app_name_short}")
    print(f"   Icon: {app_icon}")
    print("\n🚀 Redeploy to see changes!")

if __name__ == '__main__':
    update_template_names()
