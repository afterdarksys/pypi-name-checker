"""PyPI Name Checker - Check package name availability across PyPI, npm, and GitHub."""

__version__ = "1.0.0"
__author__ = "After Dark Systems"

from .checker import NameChecker, CheckResult

__all__ = ["NameChecker", "CheckResult", "__version__"]
