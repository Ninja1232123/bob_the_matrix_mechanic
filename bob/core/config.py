"""
Bob's Configuration - User preferences and settings
"""

from pathlib import Path
import json
from typing import Any, Dict

class BobConfig:
    """Bob's configuration manager"""
    
    def __init__(self, project_path: Path = None):
        if project_path is None:
            project_path = Path.cwd()
        
        self.config_file = project_path / '.bob' / 'config.json'
        self.config_file.parent.mkdir(exist_ok=True)
        
        self.config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file"""
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return self._default_config()
    
    def _default_config(self) -> Dict[str, Any]:
        """Get default configuration"""
        return {
            'auto_learn': True,
            'confidence_threshold': 0.7,
            'max_suggestions': 5,
            'watch_patterns': ['*.py', '*.js', '*.ts'],
            'ignore_patterns': ['node_modules/', 'venv/', '__pycache__/'],
        }
    
    def _save_config(self):
        """Save configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any):
        """Set configuration value"""
        self.config[key] = value
        self._save_config()
    
    def show_all(self):
        """Show all configuration"""
        from rich.console import Console
        from rich.table import Table
        
        console = Console()
        table = Table(show_header=True, header_style="bold cyan")
        table.add_column("Setting", style="cyan")
        table.add_column("Value", style="green")
        
        for key, value in self.config.items():
            table.add_row(key, str(value))
        
        console.print("\n💭 [Bob] My current configuration:\n")
        console.print(table)
        console.print()
