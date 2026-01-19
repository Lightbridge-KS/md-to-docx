# Markdown to Docx Tool

A Python CLI tool for rendering Markdown documents to DOCX format using **Quarto** with the exact same file name.

## Directory Structure

```
markdown/          # Input Markdown files
docx/              # Output DOCX files
template/          # Optional DOCX templates (auto-detected)
src/md_to_docx/    # Core library
```

## Usage (Makefile)

```bash
make list                    # List available Markdown files
make render FILE=doc.md      # Render single file
make render-all              # Render all files
make clean                   # Remove generated DOCX files
```

### With Custom Template

Place a `.docx` template in `template/` — it will be auto-detected. Or specify explicitly:

```bash
make render FILE=doc.md TEMPLATE=custom.docx
```

## Dependencies

- Python 3.13+
- Quarto CLI (installed separately from https://quarto.org)

## Architecture

- `DocxRenderer` class in `src/md_to_docx/renderer.py` handles all rendering
- Uses `subprocess` to call Quarto (not the `quarto` Python package) for reliable `--reference-doc` support
- Quarto's `--output-dir` requires absolute paths (it interprets relative paths from input file's directory)