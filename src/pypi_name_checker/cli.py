"""Command-line interface for pypi-name-checker."""

import argparse
import sys
from typing import List

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from .checker import NameChecker, CheckResult


console = Console()


def format_availability(available: bool) -> str:
    """Format availability status with emoji.

    Args:
        available: Whether the name is available

    Returns:
        Formatted string with emoji
    """
    if available is None:
        return "[yellow]❓ Unknown[/yellow]"
    return "[green]✅ Available[/green]" if available else "[red]❌ Taken[/red]"


def display_result(result: CheckResult, show_details: bool = True):
    """Display check result in a beautiful format.

    Args:
        result: CheckResult to display
        show_details: Whether to show detailed info
    """
    # Create main table
    table = Table(
        title=f"[bold cyan]Checking: {result.name}[/bold cyan]",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold magenta"
    )

    table.add_column("Platform", style="cyan", no_wrap=True)
    table.add_column("Status", justify="center")

    if show_details:
        table.add_column("Details", style="dim")

    # Add PyPI
    pypi_details = ""
    if show_details and not result.pypi_available:
        if result.pypi_downloads:
            pypi_details = f"📊 {result.pypi_downloads:,} downloads/month"
        if result.pypi_url:
            pypi_details += f"\n{result.pypi_url}" if pypi_details else result.pypi_url

    table.add_row(
        "PyPI",
        format_availability(result.pypi_available),
        pypi_details if show_details else ""
    )

    # Add npm
    npm_details = ""
    if show_details and not result.npm_available and result.npm_url:
        npm_details = result.npm_url

    table.add_row(
        "npm",
        format_availability(result.npm_available),
        npm_details if show_details else ""
    )

    # Add GitHub
    github_details = ""
    if show_details and not result.github_available:
        if result.github_stars:
            github_details = f"⭐ {result.github_stars:,} stars"
        if result.github_url:
            github_details += f"\n{result.github_url}" if github_details else result.github_url

    table.add_row(
        "GitHub",
        format_availability(result.github_available),
        github_details if show_details else ""
    )

    console.print(table)

    # Overall verdict
    if result.is_fully_available:
        console.print(Panel(
            "[bold green]🎉 Great news! This name is available on all platforms![/bold green]",
            style="green",
            box=box.ROUNDED
        ))
    elif result.available_count > 0:
        console.print(Panel(
            f"[bold yellow]⚠️  Available on {result.available_count}/3 platforms[/bold yellow]",
            style="yellow",
            box=box.ROUNDED
        ))
    else:
        console.print(Panel(
            "[bold red]❌ This name is taken on all platforms[/bold red]",
            style="red",
            box=box.ROUNDED
        ))

    console.print()


def display_multiple_results(results: List[CheckResult]):
    """Display multiple check results in a compact table.

    Args:
        results: List of CheckResult objects
    """
    table = Table(
        title="[bold cyan]Name Availability Check Results[/bold cyan]",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold magenta"
    )

    table.add_column("Name", style="cyan", no_wrap=True)
    table.add_column("PyPI", justify="center")
    table.add_column("npm", justify="center")
    table.add_column("GitHub", justify="center")
    table.add_column("Score", justify="center")

    for result in results:
        score = f"{result.available_count}/3"
        score_style = "green" if result.is_fully_available else "yellow" if result.available_count > 0 else "red"

        table.add_row(
            result.name,
            format_availability(result.pypi_available),
            format_availability(result.npm_available),
            format_availability(result.github_available),
            f"[{score_style}]{score}[/{score_style}]"
        )

    console.print(table)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Check if your package name is available on PyPI, npm, and GitHub",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  pypi-check mypackage              # Check single name
  pypi-check pkg1 pkg2 pkg3         # Check multiple names
  pypi-check mypackage --suggest    # Get alternative suggestions
  pypi-check mypackage --no-details # Compact output

Made with ❤️  by After Dark Systems
https://afterdarksys.com | https://pypi.org/user/afterdarksys/
        """
    )

    parser.add_argument(
        'names',
        nargs='+',
        help='Package name(s) to check'
    )

    parser.add_argument(
        '-s', '--suggest',
        action='store_true',
        help='Suggest alternative names if taken'
    )

    parser.add_argument(
        '-n', '--num-suggestions',
        type=int,
        default=5,
        help='Number of alternative suggestions (default: 5)'
    )

    parser.add_argument(
        '--no-details',
        action='store_true',
        help='Hide detailed information'
    )

    parser.add_argument(
        '--timeout',
        type=int,
        default=10,
        help='Request timeout in seconds (default: 10)'
    )

    parser.add_argument(
        '-v', '--version',
        action='version',
        version='pypi-name-checker 1.0.0'
    )

    args = parser.parse_args()

    # Initialize checker
    checker = NameChecker(timeout=args.timeout)

    try:
        console.print()

        if len(args.names) == 1:
            # Single name check with details
            name = args.names[0]
            console.print(f"[bold]Checking availability for:[/bold] [cyan]{name}[/cyan]\n")

            with console.status("[bold green]Checking PyPI, npm, and GitHub...", spinner="dots"):
                result = checker.check(name)

            display_result(result, show_details=not args.no_details)

            # Suggest alternatives if requested and name is not fully available
            if args.suggest and not result.is_fully_available:
                console.print("[bold]Looking for alternatives...[/bold]\n")

                with console.status("[bold green]Generating suggestions...", spinner="dots"):
                    suggestions = checker.suggest_alternatives(name, args.num_suggestions)

                if suggestions:
                    console.print("[green]✨ Available alternatives:[/green]")
                    for suggestion in suggestions:
                        console.print(f"  • [cyan]{suggestion}[/cyan]")
                    console.print()
                else:
                    console.print("[yellow]No available alternatives found. Try a different base name.[/yellow]\n")

        else:
            # Multiple names - compact table
            console.print(f"[bold]Checking {len(args.names)} names...[/bold]\n")

            with console.status("[bold green]Checking all platforms...", spinner="dots"):
                results = [checker.check(name) for name in args.names]

            display_multiple_results(results)

        console.print()

    except KeyboardInterrupt:
        console.print("\n[yellow]Cancelled by user[/yellow]")
        sys.exit(130)

    except Exception as e:
        console.print(f"\n[red]Error: {e}[/red]")
        sys.exit(1)


if __name__ == "__main__":
    main()
