#!/usr/bin/env python3
"""
Main entry point for the Todo CLI application.

This module starts the application and manages the main execution flow.
"""

from todo_app.cli.main_cli import TodoApp


def main():
    """Main function to start the Todo CLI application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()