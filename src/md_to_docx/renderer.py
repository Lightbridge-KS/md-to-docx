"""Markdown to DOCX renderer using Quarto."""

from __future__ import annotations

import subprocess
from pathlib import Path

from .exceptions import RenderError, TemplateNotFoundError


class DocxRenderer:
    """Renders Markdown files to DOCX using Quarto."""

    def __init__(
        self,
        input_dir: Path = Path("markdown"),
        output_dir: Path = Path("docx"),
        template_dir: Path = Path("template"),
        template_file: str | None = None,
    ) -> None:
        """Initialize the renderer.

        Parameters
        ----------
        input_dir
            Directory containing Markdown files.
        output_dir
            Directory for output DOCX files.
        template_dir
            Directory containing DOCX templates.
        template_file
            Specific template filename to use (auto-detected if None).
        """
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.template_dir = Path(template_dir)
        self.template_file = template_file

    def render(self, filename: str) -> Path:
        """Render a single Markdown file to DOCX.

        Parameters
        ----------
        filename
            Name of the Markdown file (with or without .md extension).

        Returns
        -------
        Path
            Path to the generated DOCX file.

        Raises
        ------
        FileNotFoundError
            If the input file does not exist.
        RenderError
            If Quarto rendering fails.
        """
        # Normalize filename
        if not filename.endswith(".md"):
            filename = f"{filename}.md"

        input_path = self.input_dir / filename
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")

        # Ensure output directory exists
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Output file has same name but .docx extension
        output_filename = Path(filename).stem + ".docx"
        output_path = self.output_dir / output_filename

        self._run_quarto(input_path, output_path)
        return output_path

    def render_all(self) -> list[Path]:
        """Render all Markdown files in the input directory.

        Returns
        -------
        list[Path]
            List of paths to generated DOCX files.
        """
        files = self.list_files()
        results: list[Path] = []

        for md_file in files:
            output_path = self.render(md_file.name)
            results.append(output_path)

        return results

    def list_files(self) -> list[Path]:
        """List all Markdown files in the input directory.

        Returns
        -------
        list[Path]
            List of Markdown file paths.
        """
        if not self.input_dir.exists():
            return []
        return sorted(self.input_dir.glob("*.md"))

    def _run_quarto(self, input_path: Path, output_path: Path) -> None:
        """Execute Quarto to render the document.

        Parameters
        ----------
        input_path
            Path to the input Markdown file.
        output_path
            Path for the output DOCX file.

        Raises
        ------
        RenderError
            If Quarto command fails.
        """
        # Quarto interprets --output-dir relative to input file, so use absolute path.
        # Don't use --output flag as it causes issues with path handling.
        # Quarto auto-names output based on input (e.g., doc.md -> doc.docx).
        cmd = [
            "quarto",
            "render",
            str(input_path),
            "--to",
            "docx",
            "--output-dir",
            str(output_path.parent.resolve()),
        ]

        template = self._detect_template()
        if template:
            # Pandoc args come after -- separator
            cmd.extend(["--", "--reference-doc", str(template.resolve())])

        try:
            subprocess.run(cmd, check=True, capture_output=True, text=True)
        except subprocess.CalledProcessError as e:
            raise RenderError(
                f"Quarto rendering failed for {input_path}:\n{e.stderr}"
            ) from e
        except FileNotFoundError as e:
            raise RenderError(
                "Quarto is not installed or not in PATH. "
                "Install it from https://quarto.org/docs/get-started/"
            ) from e

    def _detect_template(self) -> Path | None:
        """Detect or validate the template file.

        Returns
        -------
        Path | None
            Path to the template file, or None if not using a template.

        Raises
        ------
        TemplateNotFoundError
            If a specified template file is not found.
        """
        if self.template_file:
            # Explicit template specified
            template_path = self.template_dir / self.template_file
            if not template_path.exists():
                raise TemplateNotFoundError(f"Template not found: {template_path}")
            return template_path

        # Auto-detect: use first .docx file in template directory
        if self.template_dir.exists():
            templates = list(self.template_dir.glob("*.docx"))
            if templates:
                return templates[0]

        return None
