#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
╔══════════════════════════════════════════════════════════════════════╗
║                    NOXA - Steganography Module                       ║
║                                                                      ║
║  Description (EN): Hide and extract secret messages in images       ║
║                    using LSB (Least Significant Bit) method         ║
║                                                                      ║
║  الوصف (AR): إخفاء واستخراج الرسائل السرية في الصور                ║
║              باستخدام طريقة LSB                                      ║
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
    import numpy as np
except ImportError:
    print("Missing libraries. Please install: pip install pillow numpy")
    sys.exit()

from config import GREEN, RED, CYAN, YELLOW
from utils import print_header, clear_screen

def hide_text(image_path, secret_text, output_path):
    try:
        img = Image.open(image_path)
        img = img.convert('RGB')
        data = np.array(img)

        secret_text += "#####" 
        binary_secret = ''.join(format(ord(i), '08b') for i in secret_text)
        data_flat = data.flatten()

        if len(binary_secret) > len(data_flat):
            print(RED + "Error: Text too long for this image!")
            input(YELLOW + "Press Enter...")
            return

        for i in range(len(binary_secret)):
            data_flat[i] = (data_flat[i] & 0xFE) | int(binary_secret[i])

        new_data = data_flat.reshape(data.shape)
        new_img = Image.fromarray(new_data)
        new_img.save(output_path)
        print(GREEN + f"Success! Text hidden in {output_path}")
    except Exception as e:
        print(RED + f"Error: {e}")
    input(YELLOW + "Press Enter...")

def extract_text(image_path):
    try:
        img = Image.open(image_path)
        img = img.convert('RGB')
        data = np.array(img)
        
        data_flat = data.flatten()
        binary_data = ""
        
        limit = 4000 * 8 
        for i in range(min(len(data_flat), limit)):
            binary_data += str(data_flat[i] & 1)

        all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
        decoded_text = ""
        for byte in all_bytes:
            char = chr(int(byte, 2))
            decoded_text += char
            if decoded_text.endswith("#####"):
                print(GREEN + f"Secret Found: {decoded_text[:-5]}")
                break
        else:
            print(RED + "No secret found (or delimiter missing).")
            
    except Exception as e:
        print(RED + f"Error: {e}")
    input(YELLOW + "Press Enter...")

def hide_menu():
    while True:
        clear_screen()
        print_header("Hide Text in Image")
        print(GREEN + "1. Hide Text")
        print(GREEN + "2. Extract Text")
        print(GREEN + "3. Back")
        choice = input(CYAN + "Enter choice: ")
        if choice == "1":
            image_path = input(CYAN + "Image path: ").strip('"')
            if not os.path.exists(image_path):
                print(RED + "File not found!")
                input(YELLOW + "Press Enter...")
                continue
            text = input(CYAN + "Text to hide: ")
            output_path = input(CYAN + "Output path (e.g. hidden.png): ").strip('"')
            hide_text(image_path, text, output_path)
        elif choice == "2":
            image_path = input(CYAN + "Image path: ").strip('"')
            extract_text(image_path)
        elif choice == "3": return