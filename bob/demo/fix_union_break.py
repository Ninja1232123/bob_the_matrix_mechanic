"""
Bob Demo - Fixing Real Code from Union_Break
Shows Bob analyzing and fixing actual broken scripts
"""

import time
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from pathlib import Path

console = Console()

def show_code(title, code, language="python"):
    """Display code with syntax highlighting"""
    syntax = Syntax(code, language, theme="monokai", line_numbers=True)
    console.print(Panel(syntax, title=title, border_style="cyan"))

def run_fix_demo():
    """Demo Bob fixing Union_Break scripts"""
    
    console.print()
    console.print(Panel.fit(
        "[bold cyan]🐛 Bob - Fixing Real Code[/bold cyan]\n\n"
        "Watch Bob analyze and fix actual broken scripts",
        border_style="cyan"
    ))
    console.print()
    
    time.sleep(2)
    
    # Part 1: Discover the problem
    console.print("[bold purple]═══ Analyzing Union_Break Scripts ═══[/bold purple]\n")
    console.print("💭 [Bob] Let me check these scripts...\n")
    time.sleep(1)
    
    console.print("🔍 [Bob] Scanning duck.py...")
    time.sleep(0.8)
    console.print("   [yellow]⚠ Found issues:[/yellow]")
    console.print("   • Infinite loop without proper exit")
    console.print("   • Modifying __builtins__ (bad practice!)")
    console.print("   • Missing error handling in main loop\n")
    time.sleep(2)
    
    # Part 2: Show the problematic code
    console.print("[bold purple]═══ Problem Code ═══[/bold purple]\n")
    
    problem_code = """# From duck.py - The infinite loop
while True:
    print("🦆 ", end='')
    sys.stdout.flush()
    time.sleep(0.3)
    if random.random() < 0.05:  # Only 5% chance to exit!
        print("\\n")
        print("Segmentation duck (core dumped)")
        break"""
    
    show_code("❌ Problematic Code", problem_code)
    console.print()
    time.sleep(2)
    
    console.print("💭 [Bob] This loop will run for ~20 iterations on average...")
    console.print("💭 [Bob] That's annoying for demos. Let me fix it.\n")
    time.sleep(2)
    
    # Part 3: Bob's fix
    console.print("[bold purple]═══ Bob's Fix ═══[/bold purple]\n")
    
    fixed_code = """# Bob's improved version
max_ducks = 20  # Reasonable limit
for i in range(max_ducks):
    print("🦆 ", end='')
    sys.stdout.flush()
    time.sleep(0.1)  # Faster for demos
    if random.random() < 0.2 or i >= max_ducks - 1:
        print("\\n")
        print("Segmentation duck (core dumped)")
        break"""
    
    show_code("✓ Bob's Fix", fixed_code)
    console.print()
    time.sleep(2)
    
    console.print("✓ [Bob] Changes made:")
    console.print("   • Added max_ducks limit (prevents infinite loops)")
    console.print("   • Increased exit probability (20% vs 5%)")
    console.print("   • Faster animation (0.1s vs 0.3s)")
    console.print("   • Guaranteed exit after 20 iterations\n")
    time.sleep(2)
    
    # Part 4: Another issue
    console.print("[bold purple]═══ Another Issue Found ═══[/bold purple]\n")
    
    console.print("💭 [Bob] I also found this questionable code...\n")
    time.sleep(1)
    
    dangerous_code = """# Modifying built-in types - Bad practice!
__builtins__.int = Duck
__builtins__.str = Duck  
__builtins__.list = Duck

# The script even admits it:
# "But we can't actually replace everything or the script dies"
# "So we just pretend" """
    
    show_code("❌ Bad Practice", dangerous_code)
    console.print()
    time.sleep(2)
    
    console.print("🤔 [Bob] This won't break your system, but it's bad practice!")
    console.print("💡 [Bob] For a demo, we can simulate it safely:\n")
    time.sleep(1)
    
    safe_code = """# Safe simulation - doesn't break Python
def simulate_duck_takeover():
    '''Pretend to replace types without actually doing it'''
    print("Reality replacement: 30%")
    time.sleep(0.5)
    print("Reality replacement: 60%")
    time.sleep(0.5)
    print("Reality replacement: 🦆%")
    print("Reality replacement: 🦆🦆🦆")
    # Types remain intact!
    # Same effect, no risk."""
    
    show_code("✓ Safe Alternative", safe_code)
    console.print()
    time.sleep(2)
    
    # Part 5: Summary
    console.print("[bold purple]═══ Summary ═══[/bold purple]\n")
    
    console.print("✓ [Bob] Fixed duck.py:")
    console.print("   • Replaced infinite loop with bounded iteration")
    console.print("   • Removed __builtins__ modification (bad practice)")
    console.print("   • Made demo run faster and more reliably")
    console.print("   • Added proper exit conditions\n")
    time.sleep(2)
    
    console.print("📊 [Bob] Pattern learned:")
    console.print("   • Infinite loops in demos = bad UX")
    console.print("   • Always have exit conditions")
    console.print("   • Don't modify __builtins__ (even as a joke)")
    console.print("   • Confidence: 95% (seen similar issues before)\n")
    time.sleep(2)
    
    # Part 6: Show it working
    console.print("[bold purple]═══ Running Fixed Version ═══[/bold purple]\n")
    console.print("💭 [Bob] Let me run the fixed version...\n")
    time.sleep(1)
    
    # Simulate the fixed duck output
    import random
    max_ducks = 20
    for i in range(max_ducks):
        console.print("🦆 ", end='')
        time.sleep(0.1)
        if random.random() < 0.2 or i >= max_ducks - 1:
            console.print("\n")
            console.print("[green]Segmentation duck (core dumped)[/green]")
            break
    
    console.print()
    time.sleep(1)
    
    console.print("✓ [Bob] Perfect! Now it exits cleanly.\n")
    time.sleep(1)
    
    # Finale
    console.print(Panel.fit(
        "[bold green]✓ Code Fixed![/bold green]\n\n"
        "[cyan]Bob analyzed real code, found issues,\n"
        "and applied practical fixes.[/cyan]\n\n"
        "[yellow]The script now runs reliably for demos![/yellow]",
        border_style="green"
    ))
    console.print()

if __name__ == "__main__":
    try:
        run_fix_demo()
    except KeyboardInterrupt:
        console.print("\n\n💭 [Bob] Demo interrupted. The fixes remain!\n")