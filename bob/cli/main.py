#!/usr/bin/env python3
"""
Bob CLI - Main entry point
All commands go through Bob
"""

import click
from rich.console import Console
from pathlib import Path
import sys

console = Console()

@click.group()
@click.version_option(version="1.0.0", prog_name="bobdev")
def cli():
    """
    👋 Bob - Your AI Development Companion
    
    Bob learns from your code, catches errors proactively, and optimizes performance.
    
    \b
    Quick Start:
      bobdev init          Initialize Bob in your project
      bobdev debug         Start debugging session
      bobdev optimize      Find performance bottlenecks
      bobdev insights      See what Bob has learned
      bobdev chat          Have a conversation with Bob
      bobdev demo          Run showcase demo
      bobdev demo-fix      Watch Bob fix real code
      bobdev demo-workflow Realistic workflow: break → fix → learn
    
    The tools are alive. They're learning. They're improving together. 🧠
    """
    pass

@cli.command()
@click.option('--path', default='.', help='Project path to initialize')
@click.option('--skip-learning', is_flag=True, help='Skip initial learning phase')
def init(path, skip_learning):
    """Initialize Bob in your project"""
    from bob.core.initialization import interactive_init
    
    project_path = Path(path).resolve()
    interactive_init(project_path, skip_learning=skip_learning)

@cli.command()
@click.option('--watch', is_flag=True, help='Watch mode - monitor continuously')
@click.option('--fix', type=click.Path(exists=True), help='Analyze and fix error log')
@click.argument('file', required=False)
def debug(watch, fix, file):
    """Start debugging session with Bob"""
    from bob.capabilities.debug import start_debug_session
    
    if watch:
        console.print("💭 [Bob] Starting debug watch mode...")
        console.print("🧠 [Bob] I'll monitor your code and suggest fixes proactively.\n")
    
    start_debug_session(watch=watch, fix_file=fix, target_file=file)

@cli.command()
@click.option('--auto', is_flag=True, help='Auto-apply safe optimizations')
@click.option('--threshold', default=2.0, help='Minimum speedup threshold (default: 2x)')
@click.argument('file', required=False)
def optimize(auto, threshold, file):
    """Find and fix performance bottlenecks"""
    from bob.capabilities.optimize import start_optimization
    
    console.print("💭 [Bob] Analyzing performance...")
    start_optimization(auto_apply=auto, threshold=threshold, target_file=file)

@cli.command()
@click.option('--security', is_flag=True, help='Focus on security analysis')
@click.option('--performance', is_flag=True, help='Focus on performance analysis')
@click.option('--search', type=str, help='Search for specific patterns')
def analyze(security, performance, search):
    """Deep dive into your codebase"""
    from bob.capabilities.analyze import start_analysis
    
    console.print("💭 [Bob] Analyzing your codebase...")
    start_analysis(security=security, performance=performance, search_query=search)

@cli.command()
@click.option('--errors', is_flag=True, help='Show error statistics')
@click.option('--style', is_flag=True, help='Show coding style analysis')
@click.option('--patterns', is_flag=True, help='Show learned patterns')
def insights(errors, style, patterns):
    """Show what Bob has learned about your code"""
    from bob.capabilities.insights import show_insights
    
    console.print("💭 [Bob] Let me show you what I've learned...\n")
    show_insights(show_errors=errors, show_style=style, show_patterns=patterns)

@cli.command()
@click.option('--interactive', '-i', is_flag=True, help='Interactive chat mode')
@click.argument('question', required=False, nargs=-1)
def chat(interactive, question):
    """Have a conversation with Bob"""
    from bob.capabilities.chat import start_chat
    
    if interactive:
        console.print("💭 [Bob] Hi! I'm here to help. Type 'exit' to quit.\n")
        start_chat(interactive=True)
    elif question:
        query = ' '.join(question)
        start_chat(query=query)
    else:
        console.print("💭 [Bob] What would you like to know?")
        console.print("   Use: bobdev chat <your question>")
        console.print("   Or: bobdev chat --interactive")

@cli.command()
@click.argument('question', nargs=-1, required=True)
def ask(question):
    """Quick question to Bob"""
    from bob.capabilities.chat import start_chat
    
    query = ' '.join(question)
    start_chat(query=query)

@cli.command()
@click.option('--days', default=30, help='Days of history to learn from')
@click.option('--force', is_flag=True, help='Force re-learning')
def learn(days, force):
    """Trigger learning from code history"""
    from bob.capabilities.learn import trigger_learning
    
    console.print(f"💭 [Bob] Learning from last {days} days of history...")
    trigger_learning(days=days, force=force)

@cli.command()
@click.argument('pattern_id', required=True)
def forget(pattern_id):
    """Remove a learned pattern"""
    from bob.core.memory import BobMemory
    
    memory = BobMemory()
    if memory.forget_pattern(pattern_id):
        console.print(f"✓ [Bob] Pattern {pattern_id} forgotten.")
    else:
        console.print(f"✗ [Bob] Pattern {pattern_id} not found.")

@cli.command()
def status():
    """Show Bob's current state"""
    from bob.core.brain import BobBrain
    
    brain = BobBrain()
    brain.show_status()

@cli.command()
@click.option('--set', 'set_config', nargs=2, multiple=True, help='Set config value')
@click.option('--get', 'get_config', help='Get config value')
@click.option('--list', 'list_config', is_flag=True, help='List all config')
def config(set_config, get_config, list_config):
    """Configure Bob's behavior"""
    from bob.core.config import BobConfig
    
    cfg = BobConfig()
    
    if set_config:
        for key, value in set_config:
            cfg.set(key, value)
            console.print(f"✓ [Bob] Set {key} = {value}")
    elif get_config:
        value = cfg.get(get_config)
        console.print(f"{get_config} = {value}")
    elif list_config:
        cfg.show_all()
    else:
        console.print("💭 [Bob] Use --set, --get, or --list to configure me.")

@cli.command()
def demo():
    """Run Bob's showcase demo"""
    from bob.demo.showcase import run_showcase
    
    run_showcase()

@cli.command(name='demo-fix')
def demo_fix():
    """Watch Bob fix real broken code"""
    from bob.demo.fix_union_break import run_fix_demo
    
    run_fix_demo()

@cli.command(name='demo-workflow')
def demo_workflow():
    """Realistic workflow: break → fix → learn → automate"""
    from bob.demo.realistic_workflow import realistic_workflow_demo
    
    realistic_workflow_demo()

@cli.command(name='demo-full')
def demo_full():
    """Complete 2-minute demo: optimize + learn + automate"""
    from bob.demo.comprehensive_demo import comprehensive_demo
    
    comprehensive_demo()

if __name__ == '__main__':
    cli()
