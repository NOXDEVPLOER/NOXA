import socket
import requests
import dns.resolver
import whois
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GREEN, RED, CYAN, YELLOW
from utils import print_header, clear_screen

def ip_info():
    ip = input(CYAN + "Enter IP: ")
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}", timeout=5).json()
        if r.get("status") == "success":
            for k in ['query', 'country', 'city', 'isp', 'org', 'as']:
                print(GREEN + f"{k.upper()}: {r.get(k)}")
        else: print(RED + "Failed.")
    except Exception as e: print(RED + f"Error: {e}")
    input(YELLOW + "Press Enter...")

def domain_info():
    d = input(CYAN + "Enter domain: ").strip()
    try:
        ip = socket.gethostbyname(d)
        print(GREEN + f"IP: {ip}")
        for t in ["A", "MX", "NS", "TXT"]:
            try:
                ans = dns.resolver.resolve(d, t)
                print(GREEN + f"{t}: {', '.join([str(r) for r in ans])}")
            except: pass
        try:
            w = whois.whois(d)
            print(GREEN + f"Registrar: {w.registrar}")
        except: pass
    except Exception as e: print(RED + f"Error: {e}")
    input(YELLOW + "Press Enter...")

def menu():
    while True:
        clear_screen()
        print_header("OSINT Tools")
        print(GREEN + "1. IP Info\n2. Domain Info\n3. Back")
        c = input(CYAN + "Choice: ")
        if c == "1": ip_info()
        elif c == "2": domain_info()
        elif c == "3": return
