#!/usr/bin/env python3
"""
Quick test to verify Bob installation works
"""

import sys
from pathlib import Path

# Add bob to path for testing
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """Test that all modules can be imported"""
    print("Testing Bob imports...")
    
    try:
        import bob
        print(f"✓ bob package imported (version {bob.__version__})")
        
        from bob.core.brain import BobBrain
        print("✓ BobBrain imported")
        
        from bob.core.memory import BobMemory
        print("✓ BobMemory imported")
        
        from bob.core.personality import BobPersonality
        print("✓ BobPersonality imported")
        
        from bob.cli.main import cli
        print("✓ CLI imported")
        
        print("\n✓ All imports successful!")
        return True
        
    except Exception as e:
        print(f"\n✗ Import failed: {e}")
        return False

def test_cli():
    """Test CLI help"""
    print("\nTesting CLI...")
    
    try:
        from click.testing import CliRunner
        from bob.cli.main import cli
        
        runner = CliRunner()
        result = runner.invoke(cli, ['--help'])
        
        if result.exit_code == 0:
            print("✓ CLI help works")
            return True
        else:
            print(f"✗ CLI failed with exit code {result.exit_code}")
            return False
            
    except Exception as e:
        print(f"✗ CLI test failed: {e}")
        return False

def test_demo():
    """Test demo command"""
    print("\nTesting demo command...")
    
    try:
        from bob.demo.showcase import run_showcase
        print("✓ Demo module loaded")
        return True
        
    except Exception as e:
        print(f"✗ Demo test failed: {e}")
        return False

if __name__ == '__main__':
    print("=" * 50)
    print("Bob Installation Test")
    print("=" * 50)
    print()
    
    all_passed = True
    all_passed &= test_imports()
    all_passed &= test_cli()
    all_passed &= test_demo()
    
    print("\n" + "=" * 50)
    if all_passed:
        print("✓ All tests passed! Bob is ready to install.")
    else:
        print("✗ Some tests failed. Check errors above.")
    print("=" * 50)
    
    sys.exit(0 if all_passed else 1)
