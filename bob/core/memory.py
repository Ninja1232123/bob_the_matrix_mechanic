"""
Bob's Memory - Unified storage for all learning
"""

import sqlite3
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any

class BobMemory:
    """Bob's unified memory system"""
    
    def __init__(self, project_path: Optional[Path] = None):
        if project_path is None:
            project_path = Path.cwd()
        
        self.project_path = project_path
        self.db_path = project_path / '.bob' / 'memory.db'
        self.db_path.parent.mkdir(exist_ok=True)
        
    def initialize(self):
        """Initialize Bob's memory database"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        # Patterns table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS patterns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pattern_type TEXT NOT NULL,
                description TEXT NOT NULL,
                frequency INTEGER DEFAULT 1,
                confidence REAL DEFAULT 0.0,
                first_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                metadata TEXT
            )
        ''')
        
        # Errors table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS errors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                error_type TEXT NOT NULL,
                message TEXT NOT NULL,
                file_path TEXT,
                line_number INTEGER,
                stack_trace TEXT,
                fixed BOOLEAN DEFAULT 0,
                fix_applied TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Preferences table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                preference TEXT NOT NULL,
                confidence REAL DEFAULT 0.0,
                examples INTEGER DEFAULT 1,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Events table (nervous system)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source TEXT NOT NULL,
                event_type TEXT NOT NULL,
                message TEXT,
                metadata TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Knowledge table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS knowledge (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                content TEXT NOT NULL,
                confidence REAL DEFAULT 0.0,
                source TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_pattern(self, pattern_type: str, description: str, metadata: Optional[Dict] = None):
        """Add or update a pattern"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        # Check if pattern exists
        cursor.execute(
            'SELECT id, frequency FROM patterns WHERE pattern_type = ? AND description = ?',
            (pattern_type, description)
        )
        result = cursor.fetchone()
        
        if result:
            # Update existing
            pattern_id, frequency = result
            new_frequency = frequency + 1
            confidence = min(99.9, 50 + (new_frequency * 5))
            
            cursor.execute('''
                UPDATE patterns 
                SET frequency = ?, confidence = ?, last_seen = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (new_frequency, confidence, pattern_id))
        else:
            # Insert new
            cursor.execute('''
                INSERT INTO patterns (pattern_type, description, metadata)
                VALUES (?, ?, ?)
            ''', (pattern_type, description, str(metadata) if metadata else None))
        
        conn.commit()
        conn.close()
    
    def get_patterns(self, pattern_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get learned patterns"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        if pattern_type:
            cursor.execute(
                'SELECT * FROM patterns WHERE pattern_type = ? ORDER BY confidence DESC',
                (pattern_type,)
            )
        else:
            cursor.execute('SELECT * FROM patterns ORDER BY confidence DESC')
        
        columns = [desc[0] for desc in cursor.description]
        patterns = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        conn.close()
        return patterns
    
    def add_error(self, error_type: str, message: str, file_path: Optional[str] = None,
                  line_number: Optional[int] = None, stack_trace: Optional[str] = None):
        """Record an error"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO errors (error_type, message, file_path, line_number, stack_trace)
            VALUES (?, ?, ?, ?, ?)
        ''', (error_type, message, file_path, line_number, stack_trace))
        
        conn.commit()
        error_id = cursor.lastrowid
        conn.close()
        return error_id
    
    def mark_error_fixed(self, error_id: int, fix_applied: str):
        """Mark an error as fixed"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE errors SET fixed = 1, fix_applied = ? WHERE id = ?
        ''', (fix_applied, error_id))
        
        conn.commit()
        conn.close()
    
    def get_error_stats(self) -> Dict[str, Any]:
        """Get error statistics"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM errors')
        total = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM errors WHERE fixed = 1')
        fixed = cursor.fetchone()[0]
        
        cursor.execute('''
            SELECT error_type, COUNT(*) as count 
            FROM errors 
            GROUP BY error_type 
            ORDER BY count DESC 
            LIMIT 5
        ''')
        top_errors = cursor.fetchall()
        
        conn.close()
        
        return {
            'total': total,
            'fixed': fixed,
            'fix_rate': (fixed / total * 100) if total > 0 else 0,
            'top_errors': top_errors
        }
    
    def add_event(self, source: str, event_type: str, message: str, metadata: Optional[Dict] = None):
        """Record an event"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO events (source, event_type, message, metadata)
            VALUES (?, ?, ?, ?)
        ''', (source, event_type, message, str(metadata) if metadata else None))
        
        conn.commit()
        conn.close()
    
    def get_recent_events(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get recent events"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM events 
            ORDER BY timestamp DESC 
            LIMIT ?
        ''', (limit,))
        
        columns = [desc[0] for desc in cursor.description]
        events = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        conn.close()
        return events
    
    def forget_pattern(self, pattern_id: int) -> bool:
        """Remove a learned pattern"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM patterns WHERE id = ?', (pattern_id,))
        deleted = cursor.rowcount > 0
        
        conn.commit()
        conn.close()
        return deleted
    
    def get_stats(self) -> Dict[str, Any]:
        """Get overall statistics"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM patterns')
        pattern_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM errors')
        error_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM events')
        event_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM preferences')
        preference_count = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'patterns': pattern_count,
            'errors': error_count,
            'events': event_count,
            'preferences': preference_count
        }
