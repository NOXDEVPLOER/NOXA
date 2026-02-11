#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
╔══════════════════════════════════════════════════════════════════════╗
║                      NOXA - Hash Tools Module                        ║
║                                                                      ║
║  Description (EN): Hash generation and cracking tools supporting    ║
║                    MD5, SHA-1, SHA-256, SHA-512, bcrypt             ║
║                                                                      ║
║  الوصف (AR): أدوات توليد وكسر الهاش تدعم                            ║
║              MD5, SHA-1, SHA-256, SHA-512, bcrypt                   ║
║                                                                      ║
║  Author: nox (@nox_dev1)                                            ║
║  Version: 1.1.0                                                     ║
║  License: Educational Use Only                                      ║
╚══════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import hashlib
import bcrypt
import passlib.hash
from utils import clear_screen, print_banner, print_header, GREEN, RED, CYAN, YELLOW, BRIGHT_CYAN, BRIGHT_GREEN, RESET, DIM
from config import GREEN, RED, CYAN, YELLOW, BRIGHT_CYAN, BRIGHT_GREEN, RESET, DIM

def hash_maker():
    clear_screen()
    print_header("Hash Creator")
    text = input(f"{CYAN}Enter text to hash: {YELLOW}").encode()
    print(f"\n{GREEN}1. MD5\n2. SHA-1\n3. SHA-256\n4. SHA-512\n5. bcrypt")
    choice = input(f"\n{CYAN}Choose algorithm: {YELLOW}")
    
    try:
        if choice == '1':
            result = hashlib.md5(text).hexdigest()
        elif choice == '2':
            result = hashlib.sha1(text).hexdigest()
        elif choice == '3':
            result = hashlib.sha256(text).hexdigest()
        elif choice == '4':
            result = hashlib.sha512(text).hexdigest()
        elif choice == '5':
            result = bcrypt.hashpw(text, bcrypt.gensalt()).decode()
        else:
            print(f"{RED}Invalid Choice")
            input()
            return

        print(f"\n{GREEN}Generated Hash: {YELLOW}{result}")
        input(f"\n{CYAN}Press Enter to continue...")
    except Exception as e:
        print(f"{RED}Error: {e}")
        input()

def cracker():
    while True:
        clear_screen()
        print_header("Hash cracker")
        print(GREEN + "1. MD5")
        print(GREEN + "2. SHA-1")
        print(GREEN + "3. SHA-256")
        print(GREEN + "4. SHA-512")
        print(GREEN + "5. bcrypt")
        print(GREEN + "6. Passlib")
        print(GREEN + "7. Back")
        choice = input(CYAN + "Enter choice: ")
        
        if choice == "7": return

        hash_val = input(CYAN + "Hash: ")
        wordlist = input(CYAN + "Wordlist: ")
        
        if not os.path.exists(wordlist):
            print(RED + "Wordlist file not found!")
            input(YELLOW + "Press Enter...")
            continue

        print(YELLOW + "Cracking...")
        try:
            with open(wordlist, "r", encoding="utf-8", errors="ignore") as f:
                found = False
                for line in f:
                    word = line.strip()
                    if not word: continue
                    
                    try:
                        if choice == "1":
                            if hashlib.md5(word.encode()).hexdigest() == hash_val: found = True
                        elif choice == "2":
                            if hashlib.sha1(word.encode()).hexdigest() == hash_val: found = True
                        elif choice == "3":
                            if hashlib.sha256(word.encode()).hexdigest() == hash_val: found = True
                        elif choice == "4":
                            if hashlib.sha512(word.encode()).hexdigest() == hash_val: found = True
                        elif choice == "5":
                            try:
                                if bcrypt.checkpw(word.encode(), hash_val.encode()): found = True
                            except: pass
                        elif choice == "6":
                            try:
                                if passlib.hash.sha256_crypt.verify(word, hash_val): found = True
                            except: pass
                        
                        if found:
                            print(GREEN + f"\n[+] Found: {word}")
                            input(YELLOW + "Press Enter...")
                            break
                    except: continue

                if not found:
                    print(RED + "Password not found in wordlist.")
                    input(YELLOW + "Press Enter...")
        except Exception as e:
            print(RED + f"Error: {e}")
            input(YELLOW + "Press Enter...")

def menu():
    while True:
        clear_screen()
        print_header("🔐 Hash Tools", text_color=BRIGHT_CYAN)
        
        print(DIM + "  Generate and crack password hashes")
        print(DIM + "  توليد وكسر هاشات كلمات المرور" + RESET)
        print()
        
        print(GREEN + "  [1] " + RESET + "Hash Generator" + DIM + " (مولد الهاش)")
        print(GREEN + "  [2] " + RESET + "Hash Cracker" + DIM + " (كاسر الهاش)")
        print(GREEN + "  [3] " + RESET + "Back" + DIM + " (رجوع)")
        print()
        print(DIM + "  © 2024 nox (@nox_dev1) | Educational Use Only" + RESET)
        print()
        
        choice = input(CYAN + "  ➤ " + RESET)
        
        if choice == "1":
            hash_maker()
        elif choice == "2":
            cracker()
        elif choice == "3":
            return
