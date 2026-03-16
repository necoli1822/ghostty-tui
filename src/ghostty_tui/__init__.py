"""Ghostty Settings TUI - A terminal UI for managing Ghostty configuration."""

from .app import GhosttySettingsTUI
from .exceptions import (
    ConfigReadError,
    ConfigValidationError,
    ConfigWriteError,
    GhosttyNotFoundError,
    GhosttyTUIError,
    SchemaParseError,
    TerminalSizeError,
    handle_error,
)

__version__ = "0.1.0"
__all__ = [
    "__version__",
    "GhosttySettingsTUI",
    "GhosttyTUIError",
    "GhosttyNotFoundError",
    "SchemaParseError",
    "ConfigReadError",
    "ConfigWriteError",
    "ConfigValidationError",
    "TerminalSizeError",
    "handle_error",
]
