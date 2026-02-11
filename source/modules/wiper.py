#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
╔══════════════════════════════════════════════════════════════════════╗
║                   NOXA - Metadata Wiper Module                       ║
║                                                                      ║
║  Description (EN): Remove EXIF metadata from images including       ║
║                    GPS location, camera info, and timestamps        ║
║                                                                      ║
║  الوصف (AR): إزالة بيانات EXIF من الصور بما في ذلك                 ║
║              موقع GPS ومعلومات الكاميرا والتواريخ                   ║
║                                                                      ║
║  Author: nox (@nox_dev1)                                            ║
║  Version: 1.1.0                                                     ║
║  License: Educational Use Only                                      ║
╚══════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from PIL import Image
except ImportError:
    print("Missing library. Please install: pip install pillow")
    sys.exit()

from utils import clear_screen, print_header, GREEN, RED, CYAN, YELLOW

def wipe_metadata(image_path, output_path):
    try:
        print(YELLOW + "Running cleaning protocols...")
        original = Image.open(image_path)
        
        clean_image = Image.new(original.mode, original.size)
        clean_image.putdata(list(original.getdata()))
        
        if hasattr(original, 'getpalette') and original.getpalette():
            clean_image.putpalette(original.getpalette())

        clean_image.save(output_path)
        
        print(GREEN + f"\n[+] SUCCESS! Image cleaned.")
        print(GREEN + f"Saved to: {output_path}")
        print(YELLOW + "All traces (GPS, Camera ID, Dates) have been nuked.")
        
    except Exception as e:
        print(RED + f"Error: {e}")
    
    input(YELLOW + "\nPress Enter to return...")

def menu():
    while True:
        clear_screen()
        print_header("Metadata Wiper")
        print(GREEN + "1. Clean Image (Remove Exif/GPS)")
        print(GREEN + "2. Back")
        
        choice = input(CYAN + "Enter choice: ")
        
        if choice == "1":
            path = input(CYAN + "Target Image Path: ").strip('"')
            if not os.path.exists(path):
                print(RED + "File not found!")
                input(YELLOW + "Press Enter...")
                continue
                
            fname, ext = os.path.splitext(path)
            default_out = f"{fname}_clean{ext}"
            
            out = input(CYAN + f"Output Path (default: {default_out}): ").strip('"')
            if not out: out = default_out
            
            wipe_metadata(path, out)
        elif choice == "2":
            return
