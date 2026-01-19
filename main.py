"""CLI entry point for md-to-docx."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.md_to_docx import DocxRenderer, MdToDocxError


def main() -> int:
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Render Markdown files to DOCX using Quarto.",
        prog="md-to-docx",
    )
    parser.add_argument(
        "command",
        choices=["render", "render-all", "list"],
        help="Command to execute",
    )
    parser.add_argument(
        "--file", "-f",
        help="Markdown filename to render (for 'render' command)",
    )
    parser.add_argument(
        "--template", "-t",
        help="Template filename in template/ directory",
    )
    parser.add_argument(
        "--input-dir", "-i",
        default="markdown",
        help="Input directory (default: markdown)",
    )
    parser.add_argument(
        "--output-dir", "-o",
        default="docx",
        help="Output directory (default: docx)",
    )

    args = parser.parse_args()

    renderer = DocxRenderer(
        input_dir=Path(args.input_dir),
        output_dir=Path(args.output_dir),
        template_file=args.template,
    )

    try:
        if args.command == "list":
            return cmd_list(renderer)
        elif args.command == "render":
            return cmd_render(renderer, args.file)
        elif args.command == "render-all":
            return cmd_render_all(renderer)
    except MdToDocxError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    return 0


def cmd_list(renderer: DocxRenderer) -> int:
    """List available Markdown files."""
    files = renderer.list_files()

    if not files:
        print("No Markdown files found in input directory.")
        return 0

    print(f"Found {len(files)} Markdown file(s):")
    for f in files:
        print(f"  - {f.name}")

    return 0


def cmd_render(renderer: DocxRenderer, filename: str | None) -> int:
    """Render a single Markdown file."""
    if not filename:
        print("Error: --file/-f is required for 'render' command", file=sys.stderr)
        return 1

    print(f"Rendering {filename}...")
    output_path = renderer.render(filename)
    print(f"Created: {output_path}")

    return 0


def cmd_render_all(renderer: DocxRenderer) -> int:
    """Render all Markdown files."""
    files = renderer.list_files()

    if not files:
        print("No Markdown files found to render.")
        return 0

    print(f"Rendering {len(files)} file(s)...")
    results = renderer.render_all()

    for path in results:
        print(f"  Created: {path}")

    print(f"Done! Rendered {len(results)} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
