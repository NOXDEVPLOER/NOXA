import os
import sys
import json
import time
from config import GREEN, RED, CYAN, YELLOW, RESET, MAGENTA, BLUE, BRIGHT_RED, BRIGHT_GREEN, BRIGHT_CYAN, BRIGHT_YELLOW, BRIGHT_MAGENTA, BRIGHT_WHITE, BOLD, DIM

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title, border_color=GREEN, text_color=None):
    print(border_color + "=" * 30 + RESET)
    
    centered = title.center(26)
    
    final_content = (text_color + centered + RESET) if text_color else centered
    
    print(border_color + "|" + RESET + f" {final_content} " + border_color + "|" + RESET)
    print(border_color + "=" * 30 + RESET)

def print_separator(char="─", length=70, color=CYAN):
    print(color + char * length + RESET)

def print_box(text, color=GREEN, width=70):
    print(color + "╔" + "═" * (width - 2) + "╗" + RESET)
    padding = (width - 2 - len(text)) // 2
    print(color + "║" + RESET + " " * padding + text + " " * (width - 2 - len(text) - padding) + color + "║" + RESET)
    print(color + "╚" + "═" * (width - 2) + "╝" + RESET)

def print_banner():
    clear_screen()
    
    print()
    print(RED + "    ███╗   ██╗ ██████╗ ██╗  ██╗ █████╗" + RESET)
    print(RED + "    ████╗  ██║██╔═══██╗╚██╗██╔╝██╔══██╗" + RESET)
    print(RED + "    ██╔██╗ ██║██║   ██║ ╚███╔╝ ███████║" + RESET)
    print(RED + "    ██║╚██╗██║██║   ██║ ██╔██╗ ██╔══██║" + RESET)
    print(RED + "    ██║ ╚████║╚██████╔╝██╔╝ ██╗██║  ██║" + RESET)
    print(RED + "    ╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝" + RESET)
    print()
    print(BRIGHT_WHITE + "    NOXA" + DIM + "│ " + RESET + CYAN + "v1.0" + RESET)
    print(DIM + "    Author: " + RESET + BRIGHT_RED + "nox " + DIM + "│ " + RESET + "Telegram: " + CYAN + "@nox_dev1" + RESET)
    print()

def check_disclaimer():
    disclaimer_file = "user_agreement.json"
    
    if os.path.exists(disclaimer_file):
        try:
            with open(disclaimer_file, "r") as f:
                data = json.load(f)
                if data.get("agreed") is True:
                    return
        except (json.JSONDecodeError, IOError):
            pass  

    clear_screen()
    
    print()
    print(BRIGHT_RED + "    ⚠️  LEGAL DISCLAIMER" + RESET)
    print()
    print(YELLOW + "    • This tool is for EDUCATIONAL & AUTHORIZED TESTING only")
    print(YELLOW + "    • Author is NOT responsible for illegal use or damage")
    print(YELLOW + "    • You are solely responsible for your actions")
    print(YELLOW + "    • Malicious use is strictly prohibited")
    print()
    
    while True:
        choice = input(BRIGHT_CYAN + "    ➤ Accept terms? " + BRIGHT_WHITE + "(yes/no): " + RESET).lower().strip()
        
        if choice in ["yes", "y"]:
            try:
                with open(disclaimer_file, "w") as f:
                    json.dump({"agreed": True, "user_accepted": True}, f, indent=4)
                print(BRIGHT_GREEN + "\n    ✓ Initializing Noxa Shadow..." + RESET)
                time.sleep(1)
                break
            except IOError as e:
                print(BRIGHT_RED + f"\n    ✗ Error: {e}" + RESET)
                input("    Press Enter to continue...")
                break
                
        elif choice in ["no", "n"]:
            try:
                with open(disclaimer_file, "w") as f:
                    json.dump({"agreed": False, "user_accepted": False}, f, indent=4)
            except IOError:
                pass
            print(BRIGHT_RED + "\n    ✗ Access denied." + RESET)
            sys.exit()
        else:
            print(BRIGHT_RED + "    ✗ Invalid input. Type 'yes' or 'no'." + RESET)


