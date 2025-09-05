"""
Legal Templates Package

This package contains all legal notice templates and related functionality
for the Law Notice Creator application.
"""

__version__ = "1.0.0"
__author__ = "Legal Notice Creator Team"

from .templates import LEGAL_TEMPLATES, get_template_fields, get_template_content
from .pdf_generator import generate_pdf

__all__ = [
    'LEGAL_TEMPLATES',
    'get_template_fields', 
    'get_template_content',
    'generate_pdf'
]