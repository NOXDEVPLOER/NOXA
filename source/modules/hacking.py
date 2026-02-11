#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
╔══════════════════════════════════════════════════════════════════════╗
║                    NOXA - Hacking Tools Module                       ║
║                                                                      ║
║  Description (EN): Integration with professional penetration        ║
║                    testing tools (Metasploit, Nmap, Hydra, etc.)    ║
║                                                                      ║
║  الوصف (AR): التكامل مع أدوات اختبار الاختراق الاحترافية           ║
║              (Metasploit, Nmap, Hydra, إلخ)                         ║
║                                                                      ║
║  Author: nox (@nox_dev1)                                            ║
║  Version: 1.1.0                                                     ║
║  License: Educational Use Only                                      ║
╚══════════════════════════════════════════════════════════════════════╝
"""

import shutil
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GREEN, RED, CYAN, YELLOW, ALLOWED_TOOLS, BRIGHT_RED, BRIGHT_CYAN, RESET, DIM
from utils import print_header, clear_screen
from security import safe_exec, safe_install

def check_install(tool):
    cmd = ALLOWED_TOOLS.get(tool, tool) 
    if not shutil.which(cmd):
        print(RED + f"{cmd} ({tool}) not found. Use Install menu first.")
        return False
    return True

TOOL_HELP = {
    "nmap": """
Basic examples:
  -sV 192.168.1.1
  -A scanme.nmap.org
  -p 22,80,443 10.0.0.1
  --top-ports 100 example.com
  -O 192.168.1.1
""",
    "tshark": """
Basic examples:
  -i eth0 -f "tcp port 80"
  -r capture.pcap
  -Y http
  -T fields -e ip.src -e ip.dst -e tcp.port
  -c 100
""",
    "hydra": """
Examples:
  -l admin -P pass.txt ssh://192.168.1.10
  -L users.txt -P pass.txt ftp://192.168.1.1
  -s 22 -l root -P pass.txt ssh://target
""",
    "sqlmap": """
Examples:
  -u "http://testphp.vulnweb.com/listproducts.php?cat=1" --dbs
  -u http://site/item.php?id=2 --tables -D dbname
  -u http://site/item.php?id=2 --dump -D dbname -T users
""",
    "john": """
Examples:
  --wordlist=rockyou.txt hashes.txt
  --show hashes.txt
  --format=NT hashes.txt
"""
}

def run_shell(tool_name, prompt_name, help_text):
    if not check_install(tool_name):
        input(YELLOW + "Press Enter...")
        return

    clear_screen()
    print_header(f"{prompt_name} Shell")
    print(GREEN + f"Type arguments for {tool_name} (e.g. {help_text})")
    print(YELLOW + "Commands: help | clear | exit\n")

    while True:
        cmd = input(CYAN + f"{prompt_name.lower()}> ").strip()
        if not cmd: continue
        if cmd.lower() in ["exit", "back"]: break
        if cmd.lower() == "clear":
            clear_screen()
            print_header(f"{prompt_name} Shell")
            continue
        
        if cmd.lower() == "help":
            print(GREEN + TOOL_HELP.get(tool_name, "No help available."))
            continue
        
        try:
            if tool_name == "metasploit-framework": # msfconsole
                 import subprocess
                 subprocess.run(["msfconsole", "-q"], shell=False)
                 break

            proc = safe_exec(tool_name, cmd)
            stdout_data = proc.stdout.read()
            stderr_data = proc.stderr.read()
            
            if stdout_data:
                print(GREEN + stdout_data)
            if stderr_data:
                print(RED + stderr_data)
                
            proc.wait()
            
        except ValueError as e:
            print(RED + f"Security Error: {e}")
        except Exception as e:
            print(RED + f"Error: {e}")

def install_menu():
    while True:
        clear_screen()
        print_header("Install Tools", text_color=RED)
        tools = ["metasploit-framework", "nmap", "wireshark", "hydra", "sqlmap", "john"]
        for i, t in enumerate(tools, 1):
            print(GREEN + f"{i}. Install {t}")
        print(GREEN + f"{len(tools)+1}. Back")
        
        c = input(CYAN + "Choice: ")
        try:
            idx = int(c) - 1
            if 0 <= idx < len(tools):
                try:
                    safe_install(tools[idx])
                    print(GREEN + "Installed.")
                except Exception as e: print(RED + str(e))
                input(YELLOW + "Press Enter...")
            elif idx == len(tools): return
        except: pass

def menu():
    while True:
        clear_screen()
        print_header("⚔️ Hacking Tools", text_color=BRIGHT_RED)
        
        print(DIM + "  Professional penetration testing tools integration")
        print(DIM + "  التكامل مع أدوات اختبار الاختراق الاحترافية" + RESET)
        print()
        
        print(GREEN + "  [1] " + RESET + "Metasploit Framework" + DIM + " (إطار عمل Metasploit)")
        print(GREEN + "  [2] " + RESET + "Nmap (Network Scanner)" + DIM + " (ماسح الشبكات)")
        print(GREEN + "  [3] " + RESET + "Wireshark/Tshark" + DIM + " (محلل الحزم)")
        print(GREEN + "  [4] " + RESET + "Hydra (Brute Force)" + DIM + " (القوة الغاشمة)")
        print(GREEN + "  [5] " + RESET + "SQLmap (SQL Injection)" + DIM + " (حقن SQL)")
        print(GREEN + "  [6] " + RESET + "John the Ripper" + DIM + " (كاسر كلمات المرور)")
        print(RED + "  [7] " + RESET + "Install Tools" + DIM + " (تثبيت الأدوات)")
        print(GREEN + "  [8] " + RESET + "Back" + DIM + " (رجوع)")
        print()
        print(DIM + "  © 2024 nox (@nox_dev1) | Educational Use Only" + RESET)
        print()
        
        c = input(CYAN + "  ➤ " + RESET)
        
        if c == "1": run_shell("metasploit-framework", "MSF", "")
        elif c == "2": run_shell("nmap", "Nmap", "-sV localhost")

        elif c == "3": 
            clear_screen()
            print_header("Wireshark Launcher")
            print(GREEN + "1. Launch Wireshark (GUI)")
            print(GREEN + "2. Launch Tshark (CLI)")
            print(GREEN + "3. Back")
            wc = input(CYAN + "Choice: ")
            if wc == "1":
                if check_install("wireshark"):
                    try:
                        import subprocess
                        subprocess.Popen(["wireshark"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                        print(GREEN + "Wireshark started in background.")
                    except Exception as e: print(RED + f"Error: {e}")
                    input(YELLOW + "Press Enter...")
            elif wc == "2":
                run_shell("tshark", "Tshark", "-i eth0")
        elif c == "4": run_shell("hydra", "Hydra", "-l user -P pass.txt ssh://ip")
        elif c == "5": run_shell("sqlmap", "SQLmap", "-u url --dbs")
        elif c == "6": run_shell("john", "John", "--format=NT hash.txt")
        elif c == "7": install_menu()
        elif c == "8": return
