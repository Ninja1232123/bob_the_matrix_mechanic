"""
Bob's Showcase Demo - Shows the unified experience
"""

import time
from rich.console import Console
from rich.panel import Panel

console = Console()

def run_showcase():
    """Run Bob's showcase demo"""
    
    console.print()
    console.print(Panel.fit(
        "[bold cyan]🚀 Bob - Your AI Development Companion[/bold cyan]\n\n"
        "Watch Bob learn, debug, and optimize in real-time",
        border_style="cyan"
    ))
    console.print()
    
    time.sleep(2)
    
    # Part 1: Initialization
    console.print("[bold purple]═══ Part 1: First Meeting ═══[/bold purple]\n")
    console.print("💭 [Bob] Hi! I'm Bob. Let me learn about your code...\n")
    time.sleep(1)
    
    console.print("🔍 Analyzing project structure...")
    time.sleep(0.8)
    console.print("   ✓ Found 1,247 Python files")
    console.print("   ✓ Detected git repository")
    console.print("   ✓ 3,421 commits in history\n")
    time.sleep(1)
    
    console.print("📚 Learning from last 30 days...")
    time.sleep(1)
    console.print("   ✓ Learned 15 coding patterns")
    console.print("   ✓ Identified 5 common error types")
    console.print("   ✓ Detected style: snake_case, well-documented\n")
    time.sleep(2)
    
    # Part 2: Debugging
    console.print("[bold purple]═══ Part 2: Proactive Debugging ═══[/bold purple]\n")
    console.print("💭 [Bob] Starting debug watch mode...\n")
    time.sleep(1)
    
    console.print("[10:30:15] 🐛 [Bob] Caught an error in utils.py:42")
    console.print("           [red]NameError: name 'pd' is not defined[/red]\n")
    time.sleep(1)
    
    console.print("💭 [Bob] I've seen this 18,116 times before (95% confidence)")
    console.print("💡 [Bob] Suggestion: Add 'import pandas as pd' at the top\n")
    time.sleep(1)
    
    console.print("✓ [Bob] Fixed! Added import statement.")
    console.print("📚 [Bob] Pattern reinforced. I'll catch this faster next time.\n")
    time.sleep(2)
    
    # Part 3: Optimization
    console.print("[bold purple]═══ Part 3: Performance Optimization ═══[/bold purple]\n")
    console.print("💭 [Bob] Analyzing performance...\n")
    time.sleep(1)
    
    console.print("⚡ [Bob] Found bottleneck: Type conversion in loop (4.2x slowdown)")
    console.print("💡 [Bob] Suggestion: Move conversion outside loop\n")
    time.sleep(1)
    
    console.print("[green]Before:[/green]")
    console.print("  for item in items:")
    console.print("      result.append(int(item))\n")
    time.sleep(1)
    
    console.print("[cyan]After:[/cyan]")
    console.print("  items = [int(x) for x in items]")
    console.print("  result.extend(items)\n")
    time.sleep(1)
    
    console.print("✓ [Bob] Estimated speedup: 4.2x\n")
    time.sleep(2)
    
    # Part 4: Learning
    console.print("[bold purple]═══ Part 4: Continuous Learning ═══[/bold purple]\n")
    console.print("💭 [Bob] Here's what I've learned about your code:\n")
    time.sleep(1)
    
    patterns = [
        ("snake_case functions", 99.9, 667),
        ("proper None checks", 90.0, 232),
        ("well documented code", 91.4, 343),
    ]
    
    for pattern, confidence, count in patterns:
        bar = "█" * int(confidence / 10) + "░" * (10 - int(confidence / 10))
        console.print(f"  {pattern:.<30} {bar} {confidence:.1f}% ({count} examples)")
        time.sleep(0.5)
    
    console.print()
    time.sleep(1)
    
    console.print("📊 [Bob] Total: 15 patterns, 32,841 errors tracked, 201 events\n")
    time.sleep(2)
    
    # Summary
    console.print(Panel.fit(
        "[bold green]✓ Demo Complete![/bold green]\n\n"
        "[cyan]Bob learned your style, caught errors proactively,\n"
        "optimized performance, and got smarter over time.[/cyan]\n\n"
        "[purple]The tools are alive. They're learning. They're improving together.[/purple]",
        border_style="green"
    ))
    console.print()
    
    console.print("[bold]Try these commands:[/bold]")
    console.print("  [cyan]bobdev init[/cyan]          - Initialize Bob in your project")
    console.print("  [cyan]bobdev debug --watch[/cyan] - Start debugging session")
    console.print("  [cyan]bobdev insights[/cyan]      - See what Bob has learned")
    console.print()
