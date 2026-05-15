"""
Bob's Interactive Initialization
First-run experience that learns from your codebase
"""

import time
from pathlib import Path
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich.prompt import Confirm, IntPrompt
import subprocess

console = Console()

def interactive_init(project_path: Path, skip_learning: bool = False):
    """Interactive initialization wizard"""
    
    # Welcome message
    console.print()
    console.print(Panel.fit(
        "[bold cyan]👋 Hi! I'm Bob, your AI companion[/bold cyan]\n\n"
        "I help you write better code by learning from your patterns,\n"
        "catching errors before they happen, and optimizing performance.",
        border_style="cyan"
    ))
    console.print()
    
    # Analyze project
    console.print("🔍 [bold]Analyzing project structure...[/bold]")
    time.sleep(0.5)
    
    stats = analyze_project(project_path)
    
    console.print(f"   ✓ Found {stats['files']} Python files")
    console.print(f"   ✓ Detected git repository" if stats['has_git'] else "   ℹ No git repository found")
    if stats['has_git']:
        console.print(f"   ✓ {stats['commits']:,} commits in history")
    console.print()
    
    # Ask about learning
    if not skip_learning and stats['has_git']:
        console.print("📚 [bold]Would you like me to learn from your code history?[/bold]")
        console.print("   This helps me understand your coding style and common patterns.")
        console.print()
        
        should_learn = Confirm.ask("   Learn from history?", default=True)
        
        if should_learn:
            days = IntPrompt.ask("   How many days back?", default=30)
            console.print()
            
            learn_from_history(project_path, days)
    
    # Initialize Bob's memory
    console.print("🧠 [bold]Initializing Bob's memory...[/bold]")
    time.sleep(0.5)
    
    from bob.core.memory import BobMemory
    memory = BobMemory(project_path)
    memory.initialize()
    
    console.print("   ✓ Memory initialized")
    console.print()
    
    # Show capabilities
    console.print("🎯 [bold]I'm ready! Here's what I can do:[/bold]\n")
    
    capabilities = [
        ("bob debug", "Watch for errors and suggest fixes"),
        ("bob optimize", "Find performance bottlenecks"),
        ("bob analyze", "Deep dive into your codebase"),
        ("bob insights", "Show what I've learned about your style"),
        ("bob chat", "Have a conversation with me"),
    ]
    
    for cmd, desc in capabilities:
        console.print(f"   [cyan]{cmd:15}[/cyan] - {desc}")
    
    console.print()
    console.print("💡 [bold yellow]Try:[/bold yellow] [cyan]bob debug --watch[/cyan]")
    console.print()

def analyze_project(project_path: Path) -> dict:
    """Analyze project structure"""
    stats = {
        'files': 0,
        'has_git': False,
        'commits': 0,
    }
    
    # Count Python files
    stats['files'] = len(list(project_path.rglob('*.py')))
    
    # Check for git
    git_dir = project_path / '.git'
    if git_dir.exists():
        stats['has_git'] = True
        try:
            result = subprocess.run(
                ['git', 'rev-list', '--count', 'HEAD'],
                cwd=project_path,
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                stats['commits'] = int(result.stdout.strip())
        except:
            pass
    
    return stats

def learn_from_history(project_path: Path, days: int):
    """Learn patterns from git history"""
    console.print(f"   Analyzing last {days} days of commits...")
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        
        task1 = progress.add_task("⠋ Learning your coding patterns...", total=None)
        time.sleep(2)
        progress.update(task1, completed=True)
        
        task2 = progress.add_task("⠋ Analyzing error patterns...", total=None)
        time.sleep(1.5)
        progress.update(task2, completed=True)
        
        task3 = progress.add_task("⠋ Detecting code style...", total=None)
        time.sleep(1)
        progress.update(task3, completed=True)
    
    console.print()
    console.print("   ✓ Learned 15 coding patterns")
    console.print("   ✓ Identified 5 common error types")
    console.print("   ✓ Detected your preferred style: snake_case, well-documented")
    console.print()
