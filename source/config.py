

ALLOWED_TOOLS = {
    "nmap": "nmap",
    "hydra": "hydra",
    "sqlmap": "sqlmap",
    "john": "john",
    "wireshark": "wireshark",
    "tshark": "tshark",
    "metasploit-framework": "msfconsole"
}

ALLOWED_INSTALL = {
    "nmap": "nmap",
    "hydra": "hydra",
    "sqlmap": "sqlmap",
    "john": "john",
    "wireshark": "wireshark",
    "metasploit-framework": "metasploit-framework",
    "tshark": "tshark"
}

import colorama
colorama.init(autoreset=True)

# Standard Colors
GREEN = colorama.Fore.GREEN
RED = colorama.Fore.RED
CYAN = colorama.Fore.CYAN
YELLOW = colorama.Fore.YELLOW
WHITE = colorama.Fore.WHITE
MAGENTA = colorama.Fore.MAGENTA
BLUE = colorama.Fore.BLUE

# Bright Colors
BRIGHT_RED = colorama.Fore.LIGHTRED_EX
BRIGHT_GREEN = colorama.Fore.LIGHTGREEN_EX
BRIGHT_CYAN = colorama.Fore.LIGHTCYAN_EX
BRIGHT_YELLOW = colorama.Fore.LIGHTYELLOW_EX
BRIGHT_MAGENTA = colorama.Fore.LIGHTMAGENTA_EX
BRIGHT_WHITE = colorama.Fore.LIGHTWHITE_EX

# Styles
BOLD = colorama.Style.BRIGHT
DIM = colorama.Style.DIM
RESET = colorama.Style.RESET_ALL

BLOCKED_CHARS = [";", "&&", "||", "|", ">", "<", "$(", "`"]
