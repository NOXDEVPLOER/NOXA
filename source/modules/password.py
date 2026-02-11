#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
╔══════════════════════════════════════════════════════════════════════╗
║                    NOXA - Password Manager Module                    ║
║                                                                      ║
║  Description (EN): Password strength checker and secure password    ║
║                    generator with customizable options              ║
║                                                                      ║
║  الوصف (AR): فاحص قوة كلمات المرور ومولد كلمات مرور آمنة            ║
║              مع خيارات قابلة للتخصيص                                ║
║                                                                      ║
║  Author: nox (@nox_dev1)                                            ║
║  Version: 1.1.0                                                     ║
║  License: Educational Use Only                                      ║
╚══════════════════════════════════════════════════════════════════════╝
"""

import re
import random
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GREEN, RED, CYAN, YELLOW, BRIGHT_CYAN, BRIGHT_GREEN, RESET, DIM
from utils import print_header, clear_screen

def check_strength():
    password = input(YELLOW + "Enter password: ")
    errors = []
    if len(password) < 8: errors.append("8+ chars")
    if not re.search("[a-z]", password): errors.append("lowercase")
    if not re.search("[A-Z]", password): errors.append("uppercase")
    if not re.search("[0-9]", password): errors.append("number")
    if not re.search(r"[!@#$%^&*]", password): errors.append("special char")
    
    if errors: print(RED + "Weak: " + ", ".join(errors))
    else: print(GREEN + "Strong password!")
    input(YELLOW + "Press Enter...")

def generate():
    clear_screen()
    print_header("🎲 Generate Secure Password", text_color=BRIGHT_GREEN)
    
    print(DIM + "  Create a strong random password with custom options")
    print(DIM + "  إنشاء كلمة مرور عشوائية قوية مع خيارات مخصصة" + RESET)
    print()
    
    try:
        length = int(input(CYAN + "  Password Length (min 8): " + RESET))
        if length < 8: raise ValueError
    except:
        print(RED + "  ✗ Invalid length!" + RESET)
        input(YELLOW + "\n  Press Enter..." + RESET)
        return

    chars = ""
    if input(CYAN + "  Include Uppercase (A-Z)? (y/n): " + RESET).lower() == 'y': 
        chars += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if input(CYAN + "  Include Lowercase (a-z)? (y/n): " + RESET).lower() == 'y': 
        chars += "abcdefghijklmnopqrstuvwxyz"
    if input(CYAN + "  Include Numbers (0-9)? (y/n): " + RESET).lower() == 'y': 
        chars += "0123456789"
    if input(CYAN + "  Include Symbols (!@#$...)? (y/n): " + RESET).lower() == 'y': 
        chars += "!@#$%^&*"

    if not chars:
        print(RED + "  ✗ No character sets selected!" + RESET)
    else:
        password = ''.join(random.choice(chars) for _ in range(length))
        print()
        print(GREEN + "  ╔" + "═" * 50 + "╗" + RESET)
        print(GREEN + "  ║ " + RESET + f"Generated Password: {BRIGHT_GREEN}{password}{RESET}")
        print(GREEN + "  ╚" + "═" * 50 + "╝" + RESET)
    input(YELLOW + "\n  Press Enter..." + RESET)

def menu():
    while True:
        clear_screen()
        print_header("🔑 Password Manager", text_color=BRIGHT_CYAN)
        
        print(DIM + "  Check password strength and generate secure passwords")
        print(DIM + "  فحص قوة كلمات المرور وتوليد كلمات مرور آمنة" + RESET)
        print()
        
        print(GREEN + "  [1] " + RESET + "Check Password Strength" + DIM + " (فحص قوة كلمة المرور)")
        print(GREEN + "  [2] " + RESET + "Generate Secure Password" + DIM + " (توليد كلمة مرور آمنة)")
        print(GREEN + "  [3] " + RESET + "Back" + DIM + " (رجوع)")
        print()
        print(DIM + "  © 2024 nox (@nox_dev1) | Educational Use Only" + RESET)
        print()
        
        c = input(CYAN + "  ➤ " + RESET)
        if c == "1": check_strength()
        elif c == "2": generate()
        elif c == "3": return
