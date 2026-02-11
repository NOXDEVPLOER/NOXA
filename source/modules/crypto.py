#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
╔══════════════════════════════════════════════════════════════════════╗
║                    NOXA - Cryptography Module                        ║
║                                                                      ║
║  Description (EN): Advanced encryption/decryption tools using       ║
║                    Fernet (AES-128) with PBKDF2 key derivation      ║
║                                                                      ║
║  الوصف (AR): أدوات تشفير/فك تشفير متقدمة باستخدام                  ║
║              Fernet (AES-128) مع اشتقاق المفاتيح PBKDF2             ║
║                                                                      ║
║  Author: nox (@nox_dev1)                                            ║
║  Version: 1.1.0                                                     ║
║  License: Educational Use Only                                      ║
╚══════════════════════════════════════════════════════════════════════╝
"""

import os
import getpass
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from base64 import urlsafe_b64encode
from cryptography.fernet import Fernet
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GREEN, RED, CYAN, YELLOW, BRIGHT_CYAN, BRIGHT_YELLOW, RESET, DIM
from utils import print_header, clear_screen

class CryptoManager:
    @staticmethod
    def derive_key(password: str, salt: bytes) -> bytes:
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=150000,
        )
        return urlsafe_b64encode(kdf.derive(password.encode()))

    def save_key(self, key, key_filename="key.secure"):
        password = getpass.getpass("🔐 Master password: ")
        salt = os.urandom(16)
        derived = self.derive_key(password, salt)
        encrypted = Fernet(derived).encrypt(key)

        with open(key_filename, "wb") as f:
            f.write(salt + encrypted)
        print(YELLOW + f"Key saved in {key_filename}")

    def load_key(self, key_filename="key.secure"):
        if not os.path.exists(key_filename):
            print(RED + f"No secure key found at {key_filename}!")
            return None

        data = open(key_filename, "rb").read()
        salt, encrypted = data[:16], data[16:]
        password = getpass.getpass("🔐 Master password: ")

        try:
            derived = self.derive_key(password, salt)
            return Fernet(derived).decrypt(encrypted)
        except:
            print(RED + "Wrong password!")
            return None

    def menu(self):
        while True:
            clear_screen()
            print_header("🔐 Cryptography Tools", text_color=BRIGHT_CYAN)
            
            print(DIM + "  Encrypt/Decrypt text and files using AES-128 encryption")
            print(DIM + "  تشفير/فك تشفير النصوص والملفات باستخدام تشفير AES-128" + RESET)
            print()
            
            print(GREEN + "  [1] " + RESET + "Text Cryptography" + DIM + " (تشفير النصوص)")
            print(GREEN + "  [2] " + RESET + "File Cryptography" + DIM + " (تشفير الملفات)")
            print(GREEN + "  [3] " + RESET + "Back" + DIM + " (رجوع)")
            print()
            print(DIM + "  © 2024 nox (@nox_dev1) | Educational Use Only" + RESET)
            print()
            
            choice = input(CYAN + "  ➤ " + RESET)

            if choice == "1": self.text_crypto()
            elif choice == "2": self.file_crypto()
            elif choice == "3": return
            else: input(RED + "Invalid! Press Enter...")

    def text_crypto(self):
        clear_screen()
        print_header("📝 Text Cryptography", text_color=BRIGHT_CYAN)
        
        print(DIM + "  Encrypt or decrypt text messages securely")
        print(DIM + "  تشفير أو فك تشفير الرسائل النصية بشكل آمن" + RESET)
        print()
        
        print(GREEN + "  [1] " + RESET + "Encrypt Text" + DIM + " (تشفير نص)")
        print(GREEN + "  [2] " + RESET + "Decrypt Text" + DIM + " (فك تشفير نص)")
        print(GREEN + "  [3] " + RESET + "Back" + DIM + " (رجوع)")
        print()
        
        choice = input(CYAN + "  ➤ " + RESET)
        
        if choice == "1":
            text = input(CYAN + "Text: ").encode()
            key_path = input(CYAN + "Key file (default: key.secure): ").strip() or "key.secure"
            key = Fernet.generate_key()
            self.save_key(key, key_path)
            print(GREEN + f"Encrypted: {Fernet(key).encrypt(text).decode()}")
        elif choice == "2":
            enc = input(CYAN + "Encrypted text: ")
            key_path = input(CYAN + "Key file (default: key.secure): ").strip() or "key.secure"
            key = self.load_key(key_path)
            if key:
                try: print(GREEN + f"Decrypted: {Fernet(key).decrypt(enc.encode()).decode()}")
                except Exception as e: print(RED + f"Failed: {e}")
        input(YELLOW + "Press Enter...")

    def file_crypto(self):
        clear_screen()
        print_header("📁 File Cryptography", text_color=BRIGHT_CYAN)
        
        print(DIM + "  Encrypt or decrypt files with chunked processing")
        print(DIM + "  تشفير أو فك تشفير الملفات مع معالجة مجزأة" + RESET)
        print()
        
        print(GREEN + "  [1] " + RESET + "Encrypt File" + DIM + " (تشفير ملف)")
        print(GREEN + "  [2] " + RESET + "Decrypt File" + DIM + " (فك تشفير ملف)")
        print(GREEN + "  [3] " + RESET + "Back" + DIM + " (رجوع)")
        print()
        
        choice = input(CYAN + "  ➤ " + RESET)

        if choice == "1":
            path = input(CYAN + "File path: ").strip('"')
            if os.path.exists(path):
                try:
                    default_key = os.path.basename(path) + ".key"
                    key_path = input(CYAN + f"Key file (default: {default_key}): ").strip() or default_key
                    key = Fernet.generate_key()
                    self.save_key(key, key_path)
                    
                    new_path = path + ".enc"
                    CHUNK_SIZE = 64 * 1024  
                    f = Fernet(key)
                    print(YELLOW + "Encrypting...")
                    
                    with open(path, "rb") as inf, open(new_path, "wb") as outf:
                        chunk_count = 0
                        while chunk := inf.read(CHUNK_SIZE):
                            encrypted_chunk = f.encrypt(chunk)
                            chunk_len = len(encrypted_chunk)
                            outf.write(chunk_len.to_bytes(4, 'big'))
                            outf.write(encrypted_chunk)
                            chunk_count += 1
                    
                    print(GREEN + f"Done: {new_path} ({chunk_count} chunks)")
                except Exception as e:
                    print(RED + f"Error: {e}")
                    if 'new_path' in locals() and os.path.exists(new_path): 
                        os.remove(new_path)
            else: print(RED + "File not found")

        elif choice == "2":
            path = input(CYAN + "File path: ").strip('"')
            default_key = os.path.basename(path).replace(".enc", "") + ".key"
            key_path = input(CYAN + f"Key file (default: {default_key}): ").strip() or default_key
            key = self.load_key(key_path)
            if key:
                try:
                    new_path = path.replace(".enc", "")
                    if new_path == path: new_path += ".dec"
                    f = Fernet(key)
                    print(YELLOW + "Decrypting...")
                    
                    with open(path, "rb") as inf, open(new_path, "wb") as outf:
                        chunk_count = 0
                        while True:
                            len_bytes = inf.read(4)
                            if not len_bytes:
                                break
                            chunk_len = int.from_bytes(len_bytes, 'big')
                            
                            encrypted_chunk = inf.read(chunk_len)
                            if not encrypted_chunk:
                                break
                            
                            decrypted = f.decrypt(encrypted_chunk)
                            outf.write(decrypted)
                            chunk_count += 1
                    
                    print(GREEN + f"Done: {new_path} ({chunk_count} chunks)")
                except Exception as e:
                    print(RED + f"Error: {e}")
                    if 'new_path' in locals() and os.path.exists(new_path): 
                        os.remove(new_path)
        
        input(YELLOW + "Press Enter...")
