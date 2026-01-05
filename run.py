import os
import sys

# Colors for professional look
R = '\033[31m' # Red
G = '\033[32m' # Green
Y = '\033[33m' # Yellow
C = '\033[36m' # Cyan
W = '\033[0m'  # White

def banner():
    os.system("clear")
    print(f"{C}====================================={W}")
    print(f"{G}      MY USEFUL TERMUX TOOL          {W}")
    print(f"{Y}          Created by: [Aapka Naam]   {W}")
    print(f"{C}====================================={W}")

def main_menu():
    banner()
    print(f"\n{W}[1] {G}Update & Upgrade Termux{W}")
    print(f"[2] {G}Setup Storage (Phone Memory){W}")
    print(f"[3] {G}Check My IP Address{W}")
    print(f"[4] {G}Install Basic Tools (Git, Python, PHP){W}")
    print(f"[0] {R}Exit{W}")
    
    choice = input(f"\n{Y}Apna option chunein: {W}")

    if choice == '1':
        print(f"{G}Updating...{W}")
        os.system("pkg update && pkg upgrade -y")
    elif choice == '2':
        os.system("termux-setup-storage")
    elif choice == '3':
        print(f"{C}Aapka IP Info niche hai:{W}")
        os.system("curl ifconfig.me")
        input(f"\n{G}Press Enter to go back...{W}")
    elif choice == '4':
        print(f"{G}Installing Packages...{W}")
        os.system("pkg install git python php nano curl wget -y")
    elif choice == '0':
        print(f"{R}Bye Bye!{W}")
        sys.exit()
    else:
        print(f"{R}Galat option!{W}")
        
    main_menu()

if __name__ == "__main__":
    main_menu()