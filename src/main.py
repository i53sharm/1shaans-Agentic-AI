"""
Main entry point for the Agentic Facility AI system.
This is the user interface layer where users interact with the agent.
"""
import os
import sys
from dotenv import load_dotenv


load_dotenv()

# Add src to path
sys.path.append('src')

# Import the agent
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
    UNDERLINE = '\033[4m'   


def print_banner():
    """Display welcome banner when the system starts."""
    banner = f"""
{Colors.CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║        🏢  AGENTIC FACILITY AI ASSISTANT  🏢              ║
║                                                           ║
║     Ask questions about buildings, costs, and space       ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
{Colors.END}

{Colors.YELLOW}Available Commands:{Colors.END}
  • Type your question naturally (e.g., "Why did costs increase?")
  • {Colors.BOLD}help{Colors.END}     - Show available commands
  • {Colors.BOLD}clear{Colors.END}    - Clear conversation history
  • {Colors.BOLD}exit{Colors.END}     - Exit the program

{Colors.GREEN}Ready to help! Ask me anything about your facilities.{Colors.END}
"""
    print(banner)


def print_help():
    """Display help information."""
    help_text = f"""
{Colors.CYAN}{Colors.BOLD}How to Use:{Colors.END}

{Colors.YELLOW}Ask Natural Questions:{Colors.END}
  • "Why did occupancy costs increase in Building A?"
  • "Which buildings have underutilized space?"
  • "What's the occupancy rate for Building B?"
  • "Compare costs between Building A and Building C"

{Colors.YELLOW}Commands:{Colors.END}
  • {Colors.BOLD}help{Colors.END}   - Show this help message
  • {Colors.BOLD}clear{Colors.END}  - Clear conversation history and start fresh
  • {Colors.BOLD}exit{Colors.END}   - Exit the program

{Colors.YELLOW}Tips:{Colors.END}
  • Be specific with building names and time periods
  • Ask follow-up questions for more detail
  • The agent can explain its reasoning
"""
    print(help_text)

def main():
    """Main function that runs the CLI interface."""
    
    # Display welcome banner
    print_banner()
    
    try:
        agent = FacilityAgent()
        print(f"{Colors.GREEN}✓ Agent initialized successfully{Colors.END}\n")
    except Exception as e:
        print(f"{Colors.RED}✗ Error initializing agent: {str(e)}{Colors.END}")
        agent = None
    
    # Conversation history (for maintaining context)
    conversation_history = []
    
    # Main interaction loop
    while True:
        try:
            # Get user input
            user_input = input(f"\n{Colors.BOLD}{Colors.BLUE}You:{Colors.END} ").strip()
            
            # Handle empty input
            if not user_input:
                continue
            
            # Handle commands
            if user_input.lower() == 'exit':
                print(f"\n{Colors.GREEN}Thanks for using Facility AI! Goodbye! 👋{Colors.END}\n")
                break
            
            elif user_input.lower() == 'help':
                print_help()
                continue
            
            elif user_input.lower() == 'clear':
                conversation_history = []
                os.system('clear' if os.name == 'posix' else 'cls')
                print(f"{Colors.GREEN}Conversation history cleared!{Colors.END}")
                print_banner()
                continue
            
            # Add user input to conversation history
            conversation_history.append({
                "role": "user",
                "content": user_input
            })
            
            # TODO: Send to agent for processing
            # For now, we'll use a placeholder response
            print(f"\n{Colors.CYAN}Agent:{Colors.END} ", end="")
            
            if agent is None:
                response = "Agent is not initialized. Please restart the application."
            else:
                response = agent.process_query(user_input, conversation_history)
            
            print(response)
            
            # Add agent response to conversation history
            conversation_history.append({
                "role": "agent",
                "content": response
            })
        
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print(f"\n\n{Colors.YELLOW}Interrupted. Type 'exit' to quit properly.{Colors.END}")
            continue
        
        except Exception as e:
            # Handle any unexpected errors
            print(f"\n{Colors.RED}Error: {str(e)}{Colors.END}")
            print(f"{Colors.YELLOW}Please try again or type 'help' for guidance.{Colors.END}")

if __name__ == "__main__":
    main()