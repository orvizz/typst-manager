"""Per-invocation CLI messages; command results are independent of verbosity."""
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Printer:
    """Keep status messages separate from requested command output."""

    quiet: bool = False
    verbose: bool = False

    def info(self, message: str) -> None:
        """Show progress unless quiet mode is active."""
        if not self.quiet:
            print(message)

    def success(self, message: str) -> None:
        """Mark a completed operation."""
        self.info(f"✓ {message}")

    def error(self, message: str) -> None:
        """Always report errors, including in quiet mode."""
        print(f"Error: {message}", file=sys.stderr)

    def warning(self, message: str) -> None:
        """Report a recoverable problem without mixing it with results."""
        print(f"Warning: {message}", file=sys.stderr)

    def debug(self, message: str) -> None:
        """Report extra diagnostics only in verbose mode."""
        if self.verbose:
            print(f"Debug: {message}", file=sys.stderr)
