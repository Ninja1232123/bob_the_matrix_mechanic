"""
Bob Demo - Realistic Workflow
Shows the actual developer experience: break → fix → learn
"""

import time
import subprocess
import sys
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table
from pathlib import Path

console = Console()

def show_code(title, code, language="python"):
    """Display code with syntax highlighting"""
    syntax = Syntax(code, language, theme="monokai", line_numbers=True)
    console.print(Panel(syntax, title=title, border_style="cyan"))

def run_command_demo(cmd, description):
    """Simulate running a command and show output"""
    console.print(f"\n[bold cyan]$ {cmd}[/bold cyan]")
    time.sleep(0.5)
    console.print(f"[dim]{description}[/dim]\n")
    time.sleep(1)

def show_database_before():
    """Show database state before learning"""
    console.print("💾 [Bob] Let me show you my current knowledge base...\n")
    time.sleep(1)
    
    table = Table(title="🧠 Bob's Knowledge Database (Before)", border_style="cyan")
    table.add_column("Pattern ID", style="cyan")
    table.add_column("Issue Type", style="yellow")
    table.add_column("Confidence", style="green")
    table.add_column("Times Seen", style="blue")
    
    # Sample existing patterns
    table.add_row("001", "Missing import pandas", "99.9%", "18,116")
    table.add_row("002", "Type conversion in loop", "95.2%", "3,421")
    table.add_row("003", "Unhandled None check", "92.1%", "1,847")
    table.add_row("004", "SQL injection risk", "98.5%", "892")
    table.add_row("...", "...", "...", "...")
    table.add_row("[dim]015[/dim]", "[dim]Last pattern[/dim]", "[dim]...[/dim]", "[dim]...[/dim]")
    
    console.print(table)
    console.print()
    console.print("📊 [Bob] Total: 15 patterns, 32,841 error instances tracked\n")
    time.sleep(2)

def show_database_after():
    """Show database state after learning"""
    console.print("💾 [Bob] Updating knowledge database...\n")
    time.sleep(1)
    
    # Show the SQL-like operation
    console.print("[dim]INSERT INTO patterns (id, type, signature, fix, confidence, seen_count)[/dim]")
    console.print("[dim]VALUES (016, 'infinite_loop_low_exit', 'while True + random < 0.05', ..., 0.95, 1)[/dim]\n")
    time.sleep(2)
    
    table = Table(title="🧠 Bob's Knowledge Database (After)", border_style="green")
    table.add_column("Pattern ID", style="cyan")
    table.add_column("Issue Type", style="yellow")
    table.add_column("Confidence", style="green")
    table.add_column("Times Seen", style="blue")
    
    # Sample existing patterns
    table.add_row("001", "Missing import pandas", "99.9%", "18,116")
    table.add_row("002", "Type conversion in loop", "95.2%", "3,421")
    table.add_row("003", "Unhandled None check", "92.1%", "1,847")
    table.add_row("004", "SQL injection risk", "98.5%", "892")
    table.add_row("...", "...", "...", "...")
    table.add_row("[bold green]016[/bold green]", "[bold green]Infinite loop (low exit)[/bold green]", "[bold green]95.0%[/bold green]", "[bold green]1[/bold green]")
    
    console.print(table)
    console.print()
    console.print("📊 [Bob] Total: [bold green]16 patterns[/bold green] (+1), 32,842 error instances tracked (+1)\n")
    time.sleep(2)
    
    console.print("✓ [Bob] Pattern saved to: nervous_system.db")
    console.print("✓ [Bob] This pattern will now be detected automatically!\n")
    time.sleep(2)

def realistic_workflow_demo():
    """Show Bob in a realistic development workflow"""
    
    console.print()
    console.print(Panel.fit(
        "[bold cyan]🔧 Bob - Realistic Workflow Demo[/bold cyan]\n\n"
        "See how Bob fits into your actual development process",
        border_style="cyan"
    ))
    console.print()
    time.sleep(2)
    
    # ═══════════════════════════════════════════════════════════
    # PART 1: The Problem - Script Fails
    # ═══════════════════════════════════════════════════════════
    
    console.print("[bold purple]═══ Step 1: Run Your Script ═══[/bold purple]\n")
    
    run_command_demo("python duck.py", "Running the script normally...")
    
    # Show the error - infinite loop of ducks
    console.print("[red]🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆[/red]")
    console.print("[red]🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 🦆 ...[/red]")
    console.print("[yellow]^C[/yellow] [dim](User hits Ctrl+C after 30 seconds)[/dim]\n")
    time.sleep(2)
    
    console.print("[red]❌ Problem: Script runs forever! Only 5% chance to exit each iteration.[/red]\n")
    time.sleep(2)
    
    # ═══════════════════════════════════════════════════════════
    # PART 2: Call Bob to Fix It
    # ═══════════════════════════════════════════════════════════
    
    console.print("[bold purple]═══ Step 2: Ask Bob to Fix It ═══[/bold purple]\n")
    
    run_command_demo("bobdev fix duck.py", "Bob analyzes the script...")
    
    console.print("💭 [Bob] Analyzing duck.py...\n")
    time.sleep(1)
    
    console.print("🔍 [Bob] Found the issue:\n")
    time.sleep(1)
    
    # Show the problematic code
    problem_code = """# Line 315-323 in duck.py
while True:
    print("🦆 ", end='')
    sys.stdout.flush()
    time.sleep(0.3)
    if random.random() < 0.05:  # Only 5% chance!
        print("\\n")
        print("Segmentation duck (core dumped)")
        break"""
    
    show_code("❌ Problematic Code", problem_code)
    console.print()
    time.sleep(2)
    
    console.print("💭 [Bob] This is an infinite loop with poor exit probability.")
    console.print("💭 [Bob] Expected iterations: ~20 (but could be 100+)")
    console.print("💭 [Bob] Let me fix this...\n")
    time.sleep(2)
    
    # Show Bob's fix
    console.print("🔧 [Bob] Applying fix...\n")
    time.sleep(1)
    
    fixed_code = """# Bob's fix - bounded iteration
max_ducks = 20  # Reasonable limit
for i in range(max_ducks):
    print("🦆 ", end='')
    sys.stdout.flush()
    time.sleep(0.1)  # Faster too
    if random.random() < 0.2 or i >= max_ducks - 1:
        print("\\n")
        print("Segmentation duck (core dumped)")
        break"""
    
    show_code("✓ Bob's Fix", fixed_code)
    console.print()
    time.sleep(2)
    
    console.print("✓ [Bob] Changes applied:")
    console.print("   • Replaced while True with bounded for loop")
    console.print("   • Added max_ducks=20 limit")
    console.print("   • Increased exit probability (5% → 20%)")
    console.print("   • Guaranteed exit after 20 iterations")
    console.print("   • Faster animation (0.3s → 0.1s)\n")
    time.sleep(2)
    
    console.print("✓ [Bob] File updated: duck.py\n")
    time.sleep(1)
    
    # ═══════════════════════════════════════════════════════════
    # PART 3: Run Again - Now It Works!
    # ═══════════════════════════════════════════════════════════
    
    console.print("[bold purple]═══ Step 3: Run Script Again ═══[/bold purple]\n")
    
    run_command_demo("python duck.py", "Running the fixed script...")
    
    # Show it working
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
    
    console.print("[green]✓ Success! Script exits cleanly in ~2 seconds.[/green]\n")
    time.sleep(2)
    
    # ═══════════════════════════════════════════════════════════
    # PART 4: Bob Learns & Updates Database (THE KEY PART!)
    # ═══════════════════════════════════════════════════════════
    
    console.print("[bold purple]═══ Step 4: Bob Learns & Updates Database ═══[/bold purple]\n")
    
    console.print("💭 [Bob] Now here's the important part...\n")
    time.sleep(1)
    
    # Show database BEFORE
    show_database_before()
    
    console.print("📚 [Bob] I'm analyzing this fix and extracting the pattern:")
    console.print()
    time.sleep(1)
    
    pattern_panel = """[cyan]Pattern Extracted:[/cyan]

[yellow]Issue Type:[/yellow] Infinite loop with low exit probability
[yellow]Signature:[/yellow] while True + random.random() < 0.05
[yellow]Fix Template:[/yellow] Replace with bounded for loop + guaranteed exit
[yellow]Confidence:[/yellow] 95% (similar to 18 other patterns)
[yellow]Code Location:[/yellow] duck.py:315-323

[green]This pattern will be saved to nervous_system.db[/green]"""
    
    console.print(Panel(pattern_panel, border_style="cyan", title="🔍 Pattern Analysis"))
    console.print()
    time.sleep(3)
    
    # Show database AFTER
    show_database_after()
    
    console.print("💭 [Bob] This is how I get smarter:")
    console.print("   • You show me a bug")
    console.print("   • I figure out the fix")
    console.print("   • I extract the pattern")
    console.print("   • I save it to my database")
    console.print("   • Next time: I catch it automatically\n")
    time.sleep(2)
    
    # ═══════════════════════════════════════════════════════════
    # PART 5: Show Automation in Action
    # ═══════════════════════════════════════════════════════════
    
    console.print("[bold purple]═══ Step 5: Automation in Action ═══[/bold purple]\n")
    
    console.print("💭 [Bob] Let me show you what happens next time...\n")
    time.sleep(1)
    
    console.print("[dim]# You write similar code in another file:[/dim]")
    console.print()
    
    new_code = """# new_script.py
while True:
    process_data()
    if random.random() < 0.1:  # 10% exit chance
        break"""
    
    show_code("new_script.py", new_code)
    console.print()
    time.sleep(2)
    
    console.print("🔍 [Bob] [bold yellow]Proactive Detection![/bold yellow]")
    console.print("💭 [Bob] Checking against database... [dim]Pattern #016 matched![/dim]")
    console.print("💭 [Bob] I recognize this from duck.py!")
    console.print("💭 [Bob] This could run for ~10 iterations (unpredictable)\n")
    time.sleep(2)
    
    console.print("💡 [Bob] Suggested fix (from pattern #016):")
    console.print()
    
    auto_fix = """# Bob's suggestion (from learned pattern)
max_iterations = 100  # Safety limit
for i in range(max_iterations):
    process_data()
    if random.random() < 0.1 or i >= max_iterations - 1:
        break"""
    
    show_code("✓ Suggested Fix", auto_fix)
    console.print()
    time.sleep(2)
    
    console.print("[green]✓ [Bob] Would you like me to apply this? (y/n)[/green]")
    console.print("[dim]# Or use: bobdev fix --auto to apply automatically[/dim]\n")
    time.sleep(2)
    
    # ═══════════════════════════════════════════════════════════
    # FINALE: The Big Picture
    # ═══════════════════════════════════════════════════════════
    
    console.print("[bold purple]═══ The Big Picture ═══[/bold purple]\n")
    
    console.print(Panel.fit(
        "[bold cyan]🧠 Bob's Learning Cycle[/bold cyan]\n\n"
        "[yellow]1. Manual Fix[/yellow] - You show Bob a bug, Bob fixes it\n"
        "[yellow]2. Pattern Extraction[/yellow] - Bob analyzes the fix\n"
        "[yellow]3. Database Update[/yellow] - Pattern saved to nervous_system.db\n"
        "[yellow]4. Proactive Detection[/yellow] - Bob catches it next time\n"
        "[yellow]5. Automated Fix[/yellow] - Bob fixes it automatically\n\n"
        "[green]The more you use Bob, the smarter Bob gets![/green]\n"
        "[green]Your debugging becomes Bob's automation.[/green]",
        border_style="green"
    ))
    console.print()
    time.sleep(2)
    
    console.print("📊 [Bob] Current Knowledge Base:")
    console.print("   • [bold green]16 coding patterns[/bold green] learned (+1 from this session)")
    console.print("   • 32,842 error patterns tracked")
    console.print("   • 95%+ confidence on common issues")
    console.print("   • Growing with every fix\n")
    time.sleep(2)
    
    console.print("💾 [Bob] All stored in:")
    console.print("   • nervous_system.db - Error patterns & fixes")
    console.print("   • kb.db - Code knowledge & style")
    console.print("   • learner.db - Learning history & confidence\n")
    time.sleep(2)
    
    console.print(Panel.fit(
        "[bold green]✓ Demo Complete![/bold green]\n\n"
        "[cyan]This is Bob's real workflow:[/cyan]\n"
        "Run → Fails → Bob fixes → Runs → Bob learns → Database updated → Automates\n\n"
        "[yellow]Try it yourself:[/yellow]\n"
        "  bobdev fix <your_file.py>\n"
        "  bobdev fix --auto  (for automatic fixes)\n"
        "  bobdev insights    (see what Bob has learned)",
        border_style="green"
    ))
    console.print()

if __name__ == "__main__":
    try:
        realistic_workflow_demo()
    except KeyboardInterrupt:
        console.print("\n\n💭 [Bob] Demo interrupted. The learning continues!\n")