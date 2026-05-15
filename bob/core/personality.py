"""
Bob's Personality - Consistent voice and character
"""

from typing import List
import random

class BobPersonality:
    """Bob's personality traits and communication style"""
    
    # Bob's emojis
    THINKING = "💭"
    BRAIN = "🧠"
    SUCCESS = "✓"
    ERROR = "🐛"
    OPTIMIZE = "⚡"
    LEARN = "📚"
    INSIGHT = "💡"
    SEARCH = "🔍"
    SECURE = "🛡️"
    TEST = "🧪"
    
    # Bob's phrases
    GREETINGS = [
        "Hi! I'm Bob, your AI companion",
        "Hey there! Bob here",
        "Hello! Ready to code together?",
    ]
    
    THINKING_PHRASES = [
        "Let me think about that...",
        "Analyzing...",
        "Hmm, interesting...",
        "I see what's happening here...",
    ]
    
    SUCCESS_PHRASES = [
        "Got it!",
        "Done!",
        "Fixed!",
        "All set!",
    ]
    
    LEARNING_PHRASES = [
        "I'll remember that!",
        "Pattern learned!",
        "Got it, I'll be faster next time!",
        "Adding to my knowledge!",
    ]
    
    @staticmethod
    def greeting() -> str:
        """Get a random greeting"""
        return random.choice(BobPersonality.GREETINGS)
    
    @staticmethod
    def thinking() -> str:
        """Get a random thinking phrase"""
        return random.choice(BobPersonality.THINKING_PHRASES)
    
    @staticmethod
    def success() -> str:
        """Get a random success phrase"""
        return random.choice(BobPersonality.SUCCESS_PHRASES)
    
    @staticmethod
    def learning() -> str:
        """Get a random learning phrase"""
        return random.choice(BobPersonality.LEARNING_PHRASES)
    
    @staticmethod
    def format_message(emoji: str, message: str) -> str:
        """Format a message with Bob's style"""
        return f"{emoji} [Bob] {message}"
