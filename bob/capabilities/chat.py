"""
Bob's Chat Capability - Conversational interface
"""

from rich.console import Console
from rich.prompt import Prompt

console = Console()

def start_chat(interactive: bool = False, query: str = None):
    """Start a conversation with Bob"""
    
    if interactive:
        console.print("💭 [Bob] Hi! I'm here to help. Ask me anything!\n")
        
        while True:
            try:
                question = Prompt.ask("\n[cyan]You[/cyan]")
                
                if question.lower() in ['exit', 'quit', 'bye']:
                    console.print("\n💭 [Bob] Goodbye! Happy coding! 🚀\n")
                    break
                
                # TODO: Implement actual chat
                console.print(f"\n💭 [Bob] You asked: {question}")
                console.print("   [yellow]Full chat capability coming soon![/yellow]")
                
            except KeyboardInterrupt:
                console.print("\n\n💭 [Bob] Goodbye! Happy coding! 🚀\n")
                break
    
    elif query:
        console.print(f"💭 [Bob] You asked: {query}\n")
        # TODO: Implement actual response
        console.print("   [yellow]Chat capability coming soon![/yellow]\n")
    
    else:
        console.print("💭 [Bob] How can I help?\n")
        console.print("   Usage:")
        console.print("     bob chat --interactive    Start interactive chat")
        console.print("     bob ask <question>        Quick question")
        console.print()
