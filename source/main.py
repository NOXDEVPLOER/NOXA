import sys
from utils import print_banner, clear_screen, check_disclaimer, print_separator, GREEN, RED, CYAN, YELLOW, BRIGHT_RED, BRIGHT_GREEN, BRIGHT_CYAN, BRIGHT_YELLOW, BRIGHT_MAGENTA, BRIGHT_WHITE, BOLD, DIM, RESET
from modules import ai, crypto, hacking, osint, password, phone, hide, hash, identity, wiper, social_ai, oracle_ai, aishell

class NoxaApp:
    def run(self):
        while True:
            print_banner()
            
            print(BOLD + BRIGHT_YELLOW + "    🔐 DATA SECURITY" + RESET)
            print()
            print(BRIGHT_GREEN + "    [1]" + RESET + " Cryptography Tools        " + BRIGHT_GREEN + "[2]" + RESET + " Hash Tools")
            print(BRIGHT_GREEN + "    [3]" + RESET + " Password Manager          " + BRIGHT_GREEN + "[4]" + RESET + " Hide Text (Steganography)")
            print(BRIGHT_GREEN + "    [5]" + RESET + " Metadata Wiper")
            print()
            
            print(BOLD + BRIGHT_YELLOW + "    ⚔️  OFFENSIVE & RECON" + RESET)
            print()
            print(BRIGHT_GREEN + "    [6]" + RESET + " Hacking Tools             " + BRIGHT_GREEN + "[7]" + RESET + " OSINT Tools")
            print(BRIGHT_GREEN + "    [8]" + RESET + " Phone Number Tools        " + BRIGHT_GREEN + "[9]" + RESET + " Fake Identity Generator")
            print()
            
            print(BOLD + BRIGHT_YELLOW + "    🧠 ARTIFICIAL INTELLIGENCE" + RESET)
            print()
            print(BRIGHT_MAGENTA + "    [10]" + RESET + " Nox Shadow AI            " + BRIGHT_MAGENTA + "[11]" + RESET + " Email AI Maker (Phishing)")
            print(BRIGHT_MAGENTA + "    [12]" + RESET + " Nox Oracle (Dorks)       " + BRIGHT_MAGENTA + "[13]" + RESET + " Nox AI Shell")
            print()
            
            print(BOLD + BRIGHT_YELLOW + "    ⚙️  SYSTEM" + RESET)
            print()
            print(BRIGHT_RED + "    [14]" + RESET + " Exit")
            print()
            
            choice = input(BRIGHT_CYAN + "    ➤ " + RESET)

            if choice == "1": crypto.CryptoManager().menu()
            elif choice == "2": hash.menu()
            elif choice == "3": password.menu()
            elif choice == "4": hide.hide_menu()
            elif choice == "5": wiper.menu()
            elif choice == "6": hacking.menu()
            elif choice == "7": osint.menu()
            elif choice == "8": phone.menu()
            elif choice == "9": identity.menu()
            elif choice == "10": 
                clear_screen()
                ai.start_chat()
            elif choice == "11": social_ai.menu()
            elif choice == "12": oracle_ai.menu()
            elif choice == "13": aishell.run_shell()
            elif choice == "14":
                print()
                print(BRIGHT_RED + "    ✓ Shutting down..." + RESET)
                print()
                sys.exit()
            else:
                print()
                input(BRIGHT_RED + "    ✗ Invalid choice! Press Enter..." + RESET)

if __name__ == "__main__":
    try:
        check_disclaimer()
        app = NoxaApp()
        app.run()
    except KeyboardInterrupt:
        print()
        print(BRIGHT_RED + "    ✗ Interrupted. Exiting..." + RESET)
        print()


