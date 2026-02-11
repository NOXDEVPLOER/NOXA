import phonenumbers
from phonenumbers import timezone, carrier, number_type, format_number, PhoneNumberFormat, region_code_for_number
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GREEN, RED, CYAN, YELLOW
from utils import print_header, clear_screen

def info():
    clear_screen()
    print_header("Phone Info")
    num = input(CYAN + "Enter number (+CountryCode...): ")
    try:
        p = phonenumbers.parse(num)
        if not phonenumbers.is_valid_number(p):
            print(RED + "Invalid number.")
        else:
            print(GREEN + f"International: {format_number(p, PhoneNumberFormat.INTERNATIONAL)}")
            print(GREEN + f"Country: {region_code_for_number(p)}")
            print(GREEN + f"Carrier: {carrier.name_for_number(p, 'en')}")
            print(GREEN + f"Timezone: {timezone.time_zones_for_number(p)}")
    except Exception as e:
        print(RED + f"Error: {e}")
    input(YELLOW + "Press Enter...")

def menu():
    while True:
        clear_screen()
        print_header("Phone Tools")
        print(GREEN + "1. Get Info\n2. Back")
        if input(CYAN + "Choice: ") == "1": info()
        else: return
