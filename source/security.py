import re
import shlex
import subprocess
from config import ALLOWED_TOOLS, ALLOWED_INSTALL, BLOCKED_CHARS
SAFE_PATTERN = re.compile(r'^[a-zA-Z0-9\s\-\._]+$')
NETWORK_PATTERN = re.compile(r'^[a-zA-Z0-9\s\-\._:/]+$')

DANGEROUS_PATTERNS = [
    r'\$\(',  # Command substitution
    r'`',     # Backticks
    r'\|\|',  # OR operator
    r'&&',    # AND operator
    r'\bsudo\b',  # sudo
    r'\brm\s+-rf',  # Dangerous delete
    r'\bchmod\b',   # Permission changes
    r'\bchown\b',   # Owner changes
    r'\.\./',  # Path traversal
    r'/etc/',  # System files
    r'/root/', # Root directory
    r'>\s*/',  # Redirect to root
]

def safe_exec(tool, user_args):
    """
    Executes a command safely with enhanced validation.
    """
    if tool not in ALLOWED_TOOLS:
        raise ValueError("Tool not allowed")

    for b in BLOCKED_CHARS:
        if b in user_args:
            raise ValueError(f"Blocked dangerous character: {b}")
    for pattern in DANGEROUS_PATTERNS:
        if re.search(pattern, user_args, re.IGNORECASE):
            raise ValueError(f"Blocked dangerous pattern detected")

    if tool in ['nmap', 'hydra', 'sqlmap']:
        if not NETWORK_PATTERN.match(user_args):
            raise ValueError("Invalid characters for network tool")
    else:
        if not SAFE_PATTERN.match(user_args):
            raise ValueError("Invalid characters detected")

    try:
        args = shlex.split(user_args)
    except ValueError as e:
        raise ValueError(f"Invalid argument format: {e}")
    for arg in args:
        if arg.startswith('/') and not arg.startswith('/dev/null'):
            raise ValueError("Absolute paths not allowed")

    cmd = [ALLOWED_TOOLS[tool]] + args

    return subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        shell=False  
    )

def safe_install(pkg):
    if pkg not in ALLOWED_INSTALL:
        raise ValueError("Install blocked")
    
    if not re.match(r'^[a-z0-9\-]+$', pkg):
        raise ValueError("Invalid package name")
    
    subprocess.run(["sudo", "apt", "install", "-y", pkg], shell=False)
