"""
Utilities Package

This package contains utility classes and functions for session management,
OpenAI integration, and other helper functionality.
"""

__version__ = "1.0.0"

from .session_manager import SessionManager
from .openai_client import OpenAIClient

__all__ = [
    'SessionManager',
    'OpenAIClient'
]