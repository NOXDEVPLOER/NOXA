#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
╔══════════════════════════════════════════════════════════════════════╗
║                  NOXA - Identity Generator Module                    ║
║                                                                      ║
║  Description (EN): Generate fake identities with random or AI-      ║
║                    powered profiles for testing purposes            ║
║                                                                      ║
║  الوصف (AR): توليد هويات وهمية بملفات عشوائية أو مدعومة بالذكاء     ║
║              الاصطناعي لأغراض الاختبار                              ║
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
    from faker import Faker
except ImportError:
    print("Missing library. Please install: pip install faker")
    sys.exit()

from utils import clear_screen, print_header, GREEN, RED, CYAN, YELLOW, RESET, BRIGHT_CYAN, BRIGHT_MAGENTA, DIM
import re
import json

def format_ai_output(text):
    if not text: return
    
    lines = text.split('\n')
    formatted_lines = []
    
    for line in lines:
        line = line.strip()
        if not line:
            formatted_lines.append("")
            continue
            
        if line.startswith("##"):
            clean_title = line.replace("#", "").strip()
            formatted_lines.append(f"\n{YELLOW}╔══ {clean_title} ══╗{RESET}")
            continue
            
        bold_match = re.match(r'\*\*(.*?)\*\*(.*)', line)
        if bold_match:
            key = bold_match.group(1).strip()
            value = bold_match.group(2).strip()
            if value.startswith(":"): value = value[1:].strip()
            formatted_lines.append(f"{GREEN}  ➤ {key}:{RESET} {value}")
            continue
            
        if line.startswith("* "):
            content = line[2:].strip()
            inner_bold = re.match(r'\*\*(.*?)\*\*(.*)', content)
            if inner_bold:
                key = inner_bold.group(1).strip()
                val = inner_bold.group(2).strip()
                if val.startswith(":"): val = val[1:].strip()
                formatted_lines.append(f"    {CYAN}• {key}:{RESET} {val}")
            else:
                formatted_lines.append(f"    {CYAN}• {content}{RESET}")
            continue
            
        formatted_lines.append(f"  {line}")

    return "\n".join(formatted_lines)
try:
    from modules.ai import gemma_chat_request
except ImportError:
    try:
        from ai import gemma_chat_request
    except ImportError:
        gemma_chat_request = None

def generate_identity():
    fake = Faker()
    
    clear_screen()
    print_header("Fake Identity Generator")
    print(YELLOW + "Generating random profile...")
    
    profile = fake.profile()
    
    print(GREEN + "\n[ PERSONAL INFO ]")
    print(GREEN + f"Name:      {fake.name()}")
    print(GREEN + f"Address:   {fake.address().replace('\n', ', ')}")
    print(GREEN + f"Birthdate: {fake.date_of_birth()}")
    print(GREEN + f"Email:     {fake.email()}")
    print(GREEN + f"Phone:     {fake.phone_number()}")
    
    print(GREEN + "\n[ EMPLOYMENT ]")
    print(GREEN + f"Job:       {fake.job()}")
    print(GREEN + f"Company:   {fake.company()}")
    
    print(GREEN + "\n[ FINANCIAL (FAKE) ]")
    print(GREEN + f"Credit Card: {fake.credit_card_number()}")
    print(GREEN + f"Expiry:      {fake.credit_card_expire()}")
    print(GREEN + f"CVV:         {fake.credit_card_security_code()}")
    print(GREEN + f"IBAN:        {fake.iban()}")
    
    print(GREEN + "\n[ DIGITAL FOOTPRINT ]")
    print(GREEN + f"Username:  {profile['username']}")
    print(GREEN + f"IPv4:      {fake.ipv4()}")
    print(GREEN + f"User-Agent:{fake.user_agent()}")

    print(YELLOW + "\n(Note: These details are randomly generated and not real persons)")

    input(YELLOW + "\nPress Enter to return...")

def generate_ai_identity():
    if not gemma_chat_request:
        print(RED + "Error: AI Module not found.")
        input("Press Enter...")
        return

    clear_screen()
    print_header("AI Fake Identity Generator")
    
    print(YELLOW + "Define specific traits? (Leave empty for random)")
    gender = input(GREEN + "Gender (e.g. Male/Female): ").strip()
    nationality = input(GREEN + "Nationality (e.g. American, Russian): ").strip()
    job = input(GREEN + "Job/Role (e.g. Hacker, Doctor): ").strip()
    extra = input(GREEN + "Extra Context (e.g. rich, debt, criminal record): ").strip()
    
    prompt = "Generate a fake identity."
    if gender: prompt += f" Gender: {gender}."
    if nationality: prompt += f" Nationality: {nationality}."
    if job: prompt += f" Job: {job}."
    if extra: prompt += f" Context: {extra}."
    
    prompt += """
    \nCRITICAL: Output MUST be a raw valid JSON object ONLY. Do not use Markdown blocks.
    Structure:
    {
        "personal": {
            "name": "Full Name",
            "address": "Street, City, Zip, Country",
            "birthdate": "YYYY-MM-DD",
            "email": "email",
            "phone": "number"
        },
        "employment": {
            "job": "Job Title",
            "company": "Company Name"
        },
        "financial": {
            "card_number": "xxxx-xxxx",
            "expiry": "MM/YY",
            "cvv": "123",
            "iban": "IBAN",
            "balance": "$xxx"
        },
        "digital": {
            "username": "user",
            "ipv4": "1.1.1.1",
            "user_agent": "agent string"
        },
        "extra": {
            "bio": "short biography",
            "personality": "traits",
            "secret": "dark secret"
        }
    }
    """
    
    print(CYAN + "\n[!] Contacting Nox Shadow AI to forge identity...\n")
    response = gemma_chat_request(prompt, print_output=False)
    
    if response:
        try:
            json_str = response.strip()
            if "```json" in json_str:
                json_str = json_str.split("```json")[1].split("```")[0].strip()
            elif "```" in json_str:
                 json_str = json_str.split("```")[1].split("```")[0].strip()
            
            data = json.loads(json_str)
            
            clear_screen()
            print_header("AI Fake Identity Generator")
            
            p = data.get("personal", {})
            print(GREEN + "\n[ PERSONAL INFO ]")
            print(GREEN + f"Name:      {p.get('name', 'N/A')}")
            print(GREEN + f"Address:   {p.get('address', 'N/A')}")
            print(GREEN + f"Birthdate: {p.get('birthdate', 'N/A')}")
            print(GREEN + f"Email:     {p.get('email', 'N/A')}")
            print(GREEN + f"Phone:     {p.get('phone', 'N/A')}")
            
            e = data.get("employment", {})
            print(GREEN + "\n[ EMPLOYMENT ]")
            print(GREEN + f"Job:       {e.get('job', 'N/A')}")
            print(GREEN + f"Company:   {e.get('company', 'N/A')}")
            
            f = data.get("financial", {})
            print(GREEN + "\n[ FINANCIAL (FAKE) ]")
            print(GREEN + f"Credit Card: {f.get('card_number', 'N/A')}")
            print(GREEN + f"Expiry:      {f.get('expiry', 'N/A')}")
            print(GREEN + f"CVV:         {f.get('cvv', 'N/A')}")
            print(GREEN + f"IBAN:        {f.get('iban', 'N/A')}")
            print(GREEN + f"Balance:     {f.get('balance', 'N/A')}")

            d = data.get("digital", {})
            print(GREEN + "\n[ DIGITAL FOOTPRINT ]")
            print(GREEN + f"Username:   {d.get('username', 'N/A')}")
            print(GREEN + f"IPv4:       {d.get('ipv4', 'N/A')}")
            print(GREEN + f"User-Agent: {d.get('user_agent', 'N/A')}")
            
            x = data.get("extra", {})
            print(GREEN + "\n[ PROFILE DEPTH ]")
            print(GREEN + f"Bio:        {x.get('bio', 'N/A')}")
            print(GREEN + f"Traits:     {x.get('personality', 'N/A')}")
            print(RED   + f"Secret:     {x.get('secret', 'N/A')}")

        except json.JSONDecodeError:
            print(RED + "Failed to parse AI response as JSON. Raw output:")
            print(YELLOW + response)
        except Exception as ex:
             print(RED + f"An error occurred: {ex}")
    else:
        print(RED + "Failed to generate identity.")
    
    input(YELLOW + "\nPress Enter to return...")

def menu():
    while True:
        clear_screen()
        print_header("🎭 Identity Generator", text_color=BRIGHT_MAGENTA)
        
        print(DIM + "  Generate fake identities for testing purposes")
        print(DIM + "  توليد هويات وهمية لأغراض الاختبار" + RESET)
        print()
        
        print(GREEN + "  [1] " + RESET + "Random Identity Generator" + DIM + " (مولد هوية عشوائي)")
        print(GREEN + "  [2] " + RESET + "AI-Powered Identity" + DIM + " (هوية مدعومة بالذكاء الاصطناعي)")
        print(GREEN + "  [3] " + RESET + "Back" + DIM + " (رجوع)")
        print()
        print(DIM + "  © 2024 nox (@nox_dev1) | Educational Use Only" + RESET)
        print()
        
        choice = input(CYAN + "  ➤ " + RESET)
        
        if choice == "1":
            generate_identity()
        elif choice == "2":
            generate_ai_identity()
        elif choice == "3":
            return
