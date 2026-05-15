"""
Bob's Insights - Show what Bob has learned
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from bob.core.memory import BobMemory

console = Console()

def show_insights(show_errors: bool = False, show_style: bool = False, show_patterns: bool = False):
    """Show Bob's learned insights"""
    
    memory = BobMemory()
    
    # If no specific flag, show everything
    show_all = not (show_errors or show_style or show_patterns)
    
    if show_all or show_patterns:
        show_learned_patterns(memory)
    
    if show_all or show_style:
        show_coding_style(memory)
    
    if show_all or show_errors:
        show_error_intelligence(memory)
    
    show_summary(memory)

def show_learned_patterns(memory: BobMemory):
    """Show learned patterns"""
    console.print("\n[bold cyan]📚 Learned Patterns[/bold cyan]\n")
    
    patterns = memory.get_patterns()
    
    if not patterns:
        console.print("   [yellow]No patterns learned yet. Keep coding![/yellow]\n")
        return
    
    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("Pattern", style="cyan")
    table.add_column("Type", style="yellow")
    table.add_column("Confidence", justify="right", style="green")
    table.add_column("Frequency", justify="right")
    
    for pattern in patterns[:10]:  # Top 10
        confidence_bar = "█" * int(pattern['confidence'] / 10) + "░" * (10 - int(pattern['confidence'] / 10))
        table.add_row(
            pattern['description'][:50],
            pattern['pattern_type'],
            f"{confidence_bar} {pattern['confidence']:.1f}%",
            str(pattern['frequency'])
        )
    
    console.print(table)
    console.print()

def show_coding_style(memory: BobMemory):
    """Show coding style preferences"""
    console.print("[bold cyan]🎨 Your Coding Style[/bold cyan]\n")
    
    patterns = memory.get_patterns(pattern_type='naming')
    
    if patterns:
        top_pattern = patterns[0]
        console.print(f"   • Function naming: [cyan]{top_pattern['description']}[/cyan]")
        console.print(f"     Confidence: [green]{top_pattern['confidence']:.1f}%[/green] ({top_pattern['frequency']} examples)")
    
    console.print()

def show_error_intelligence(memory: BobMemory):
    """Show error statistics"""
    console.print("[bold cyan]🐛 Error Intelligence[/bold cyan]\n")
    
    stats = memory.get_error_stats()
    
    console.print(f"   • Total errors tracked: [yellow]{stats['total']:,}[/yellow]")
    console.print(f"   • Successfully fixed: [green]{stats['fixed']}[/green]")
    console.print(f"   • Fix rate: [green]{stats['fix_rate']:.1f}%[/green]")
    
    if stats['top_errors']:
        console.print("\n   [bold]Most common errors:[/bold]")
        for error_type, count in stats['top_errors']:
            console.print(f"     • {error_type}: {count:,} occurrences")
    
    console.print()

def show_summary(memory: BobMemory):
    """Show overall summary"""
    stats = memory.get_stats()
    
    summary = f"""
[bold cyan]🧠 Bob's Intelligence Summary[/bold cyan]

  Patterns learned: [green]{stats['patterns']}[/green]
  Errors tracked: [yellow]{stats['errors']}[/yellow]
  Events recorded: [cyan]{stats['events']}[/cyan]
  
  [purple]💡 The more you code, the smarter I get![/purple]
"""
    
    console.print(Panel(summary.strip(), border_style="cyan"))
    console.print()
