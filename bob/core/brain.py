"""
Bob's Brain - Central orchestrator
"""

from rich.console import Console
from rich.table import Table
from bob.core.memory import BobMemory

console = Console()

class BobBrain:
    """Bob's central intelligence"""
    
    def __init__(self):
        self.memory = BobMemory()
    
    def show_status(self):
        """Show Bob's current status"""
        console.print("\n💭 [Bob] Here's my current status:\n")
        
        stats = self.memory.get_stats()
        
        table = Table(show_header=False)
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green", justify="right")
        
        table.add_row("Patterns learned", str(stats['patterns']))
        table.add_row("Errors tracked", str(stats['errors']))
        table.add_row("Events recorded", str(stats['events']))
        table.add_row("Preferences stored", str(stats['preferences']))
        
        console.print(table)
        console.print("\n💡 [Bob] I'm learning and improving with every interaction!\n")
