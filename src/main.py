"""
CLI for the Real Estate AI Agent.
"""
import os
import sys
from dotenv import load_dotenv

load_dotenv()
sys.path.append('src')

from agents.facility_agent import FacilityAgent


class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'


def print_banner():
    print(f"""
{Colors.CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║         LISTING COPILOT — REAL ESTATE AGENT AI            ║
║                                                           ║
║     Comps · Pricing · Buyer match · Market · Outreach     ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
{Colors.END}

{Colors.YELLOW}Commands:{Colors.END} help · clear · exit
{Colors.GREEN}Try:{Colors.END} "Comps for LST-1002" or "2-bed condos under $850k"
""")


def print_help():
    print(f"""
{Colors.CYAN}Examples:{Colors.END}
  • Find 2-bed condos under $850k in Toronto
  • Run comps and pricing strategy for LST-1002
  • Which listings are stale and need price cuts?
  • Match a buyer with $1.2M budget wanting 3+ beds
  • How is the Toronto market right now?
""")


def main():
    print_banner()
    try:
        agent = FacilityAgent()
        print(f"{Colors.GREEN}✓ Agent ready{Colors.END}\n")
    except Exception as e:
        print(f"{Colors.RED}✗ Init failed: {e}{Colors.END}")
        agent = None

    history = []
    while True:
        try:
            user_input = input(f"\n{Colors.BOLD}{Colors.BLUE}You:{Colors.END} ").strip()
            if not user_input:
                continue
            if user_input.lower() == 'exit':
                print(f"\n{Colors.GREEN}Goodbye!{Colors.END}\n")
                break
            if user_input.lower() == 'help':
                print_help()
                continue
            if user_input.lower() == 'clear':
                history = []
                os.system('clear' if os.name == 'posix' else 'cls')
                print_banner()
                continue

            history.append({"role": "user", "content": user_input})
            print(f"\n{Colors.CYAN}Agent:{Colors.END} ", end="")
            if agent is None:
                response = "Agent not initialized."
            else:
                result = agent.process_query(user_input, history)
                response = result.response
            print(response)
            history.append({"role": "agent", "content": response})
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}Type 'exit' to quit.{Colors.END}")
        except Exception as e:
            print(f"\n{Colors.RED}Error: {e}{Colors.END}")


if __name__ == "__main__":
    main()
