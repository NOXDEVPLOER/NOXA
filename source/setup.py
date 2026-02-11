import os
import sys
import subprocess
import shutil
import platform
import colorama
from config import GREEN, RED, CYAN, YELLOW, RESET, MAGENTA, BLUE, BRIGHT_RED, BRIGHT_GREEN, BRIGHT_CYAN, BRIGHT_YELLOW, BRIGHT_MAGENTA, BRIGHT_WHITE, BOLD, DIM

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    print(CYAN +"""
    ███╗   ██╗ ██████╗ ██╗  ██╗ █████╗
    ████╗  ██║██╔═══██╗╚██╗██╔╝██╔══██╗
    ██╔██╗ ██║██║   ██║ ╚███╔╝ ███████║
    ██║╚██╗██║██║   ██║ ██╔██╗ ██╔══██║
    ██║ ╚████║╚██████╔╝██╔╝ ██╗██║  ██║
    ╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝
    
    NOXA INSTALLATION & CHECK SCRIPT
    """)

REQUIRED_PACKAGES = [
    "requests",
    "colorama",
    "cryptography",
    "pillow",
    "numpy",
    "phonenumbers",
    "faker",
    "dnspython",
    "python-whois",
    "bcrypt",
    "passlib",
    "urllib3"
]

def check_python_version():
    print(YELLOW +"[*] Checking Python version...")
    if sys.version_info < (3, 8):
        print(RED +" [!] Error: Python 3.8+ is required.")
        sys.exit(1)
    print(GREEN +" [v] Python version OK.")

def install_requirements():
    print(YELLOW +"\n[*] Installing Python dependencies...")
    req_file = "requirements.txt"
    
    try:
        with open(req_file, "w") as f:
            for package in REQUIRED_PACKAGES:
                f.write(f"{package}\n")
        print(GREEN +f" [v] Created/Updated {req_file} with required packages.")
    except Exception as e:
        print(RED +f" [!] Error writing {req_file}: {e}")
        return

    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", req_file])
        print(GREEN +" [v] Dependencies installed successfully.")
    except subprocess.CalledProcessError:
        print(RED +" [!] Error installing dependencies.")

def check_external_tools():
    print(YELLOW +"\n[*] Checking external tools (Kali Linux Tools)...")
    tools = [
        "nmap",
        "msfconsole",  # metasploit
        "wireshark",
        "hydra",
        "sqlmap",
        "john"
    ]
    
    missing = []
    for tool in tools:
        if shutil.which(tool):
            print(GREEN +f" [v] {tool}: Found")
        else:
            print(RED +f" [x] {tool}: MISSING")
            missing.append(tool)
    
    if missing:
        print(YELLOW +"\n[!] WARNING: Some hacking tools are missing.")
        print(YELLOW +"    Functionality relying on these tools will not work.")
        if platform.system() == "Linux":
            print(YELLOW +"    Install them using: sudo apt install " + " ".join(missing))
        elif platform.system() == "Windows":
            print(YELLOW +"    Please install them manually or add them to your PATH.")
    else:
        print(GREEN +"\n[v] All external tools found. You are ready to rock!")

def main():
    clear_screen()
    print_banner()
    check_python_version()
    
    confirm = input("\nDo you want to install Python requirements? (y/n): ")
    if confirm.lower() == 'y':
        install_requirements()
    
    check_external_tools()
    
    print(GREEN +"\n[+] Setup complete. You can now run 'python main.py'")
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
