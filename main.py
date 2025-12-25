import json
import os
import logging
from datetime import datetime, timedelta
from time import sleep
from tqdm import tqdm
import matplotlib.pyplot as plt

# --- COLOR CONSTANTS ---
G = "\033[92m"  # Green
Y = "\033[93m"  # Yellow
R = "\033[91m"  # Red
B = "\033[94m"  # Blue
C = "\033[96m"  # Cyan
BOLD = "\033[1m"
RESET = "\033[0m"

# --- LOGGING SETUP ---
logging.basicConfig(
    filename="bpl_log.txt",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    print(f"""{BOLD}{C}
██████╗ ██████╗ ██╗     
██╔══██╗██╔══██╗██║     
██████╔╝██████╔╝██║     
██╔══██╗██╔═══╝ ██║     
██████╔╝██║     ███████╗
╚═════╝ ╚═╝     ╚══════╝
{RESET}""")
    print(f"{Y}🏏  BPL 2025 ULTIMATE COMMAND CENTER  🏏{RESET}")
    
def load_data():
    try:
        with open("bpl_data.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        logging.error("Data file missing")
        print(f"{R}Error: 'bpl_data.json' not found!{RESET}")
        return None

def show_help():
    print(f"""
{BOLD}{C}COMMAND LIST:{RESET}
{G}h{RESET}     - Help Menu
{G}ts{RESET}    - {Y}Tomorrow's{RESET} Schedule
{G}as{RESET}    - {Y}All{RESET} Matches
{G}fd{RESET}    - Find by {Y}Date{RESET} (YYYY-MM-DD)
{G}ft{RESET}    - Find by {Y}Team{RESET}
{G}fv{RESET}    - Find by {Y}Venue{RESET}
{G}tos{RESET}   - {Y}Today's{RESET} Schedule
{G}pt{RESET}    - {Y}Points Table{RESET} (Ranked)
{G}pc{RESET}    - {Y}Points Chart{RESET} (Graph)
{R}q{RESET}     - Exit
""")

def print_match(m):
    print(f"{C}Match #{m['match_no']}{RESET} | {BOLD}{m['team1']}{RESET} {R}vs{RESET} {BOLD}{m['team2']}{RESET}")
    print(f"   📅 {m['date']} | ⏰ {B}{m['time']}{RESET} | 📍 {Y}{m['venue']}{RESET}")
    print("-" * 50)

def loading_animation(task="Loading"):
    for _ in tqdm(range(30), desc=task, ncols=70, colour="cyan"):
        sleep(0.02)

def show_points_chart(points_table):
    teams = [t['team'] for t in points_table]
    points = [t['P'] for t in points_table]
    plt.barh(teams, points, color="green")
    plt.xlabel("Points")
    plt.title("BPL Points Table")
    plt.show()

def main():
    data = load_data()
    if not data: return
    
    matches = data["matches"]
    points_table = data["points_table"]

    clear_screen()
    banner()
    show_help()

    while True:
        today_str = datetime.today().strftime("%Y-%m-%d")
        tomorrow_str = (datetime.today() + timedelta(days=1)).strftime("%Y-%m-%d")
        
        cmd = input(f"{BOLD}{G}BPL >> {RESET}").lower().strip()
        logging.info(f"User ran command: {cmd}")

        if cmd == 'q':
            print(f"{Y}Goodbye!{RESET}")
            break
        
        elif cmd == "h":
            show_help()

        elif cmd == "ts":
            loading_animation("Fetching Tomorrow's Matches")
            print(f"\n{BOLD}{Y}TOMORROW'S MATCHES ({tomorrow_str}):{RESET}")
            found = [m for m in matches if m["date"] == tomorrow_str]
            if not found: print(f"{R}No matches tomorrow.{RESET}")
            for m in found: print_match(m)

        elif cmd == "as":
            loading_animation("Fetching All Matches")
            print(f"\n{BOLD}{C}FULL TOURNAMENT SCHEDULE:{RESET}")
            for m in matches: print_match(m)

        elif cmd == "fd":
            date = input("Enter date (YYYY-MM-DD): ")
            found = [m for m in matches if m["date"] == date]
            if not found: print(f"{R}No matches found on {date}.{RESET}")
            for m in found: print_match(m)

        elif cmd == "ft":
            team = input("Enter Team Name: ").lower()
            found = [m for m in matches if team in m["team1"].lower() or team in m["team2"].lower()]
            if not found: print(f"{R}No matches found for '{team}'.{RESET}")
            for m in found: print_match(m)

        elif cmd == "fv":
            venue = input("Enter Venue Name: ").lower()
            found = [m for m in matches if venue in m["venue"].lower()]
            if not found: print(f"{R}No matches found at '{venue}'.{RESET}")
            for m in found: print_match(m)

        elif cmd == "tos":
            loading_animation("Fetching Today's Matches")
            print(f"\n{BOLD}{G}TODAY'S MATCHES ({today_str}):{RESET}")
            found = [m for m in matches if m["date"] == today_str]
            if not found: print(f"{R}No matches today.{RESET}")
            for m in found: print_match(m)

        elif cmd == "pt":
            print(f"\n{BOLD}{Y}🏆 BPL POINTS TABLE (RANKED) 🏆{RESET}")
            print(f"{BOLD}{'Team':<20} | {'M':<2} | {'W':<2} | {'L':<2} | {'Pts':<3} | {'NRR'}{RESET}")
            print("-" * 55)
            ranked = sorted(points_table, key=lambda x: (x['P'], float(x['NRR'])), reverse=True)
            for t in ranked:
                color = G if t['P'] > 0 else RESET
                print(f"{color}{t['team']:<20}{RESET} | {t['M']:<2} | {t['W']:<2} | {t['L']:<2} | {BOLD}{t['P']:<3}{RESET} | {t['NRR']}")
            print("\n")

        elif cmd == "pc":
            show_points_chart(points_table)

        else:
            print(f"{R}Unknown command. Type 'h' for help.{RESET}")

if __name__ == "__main__":
    main()
