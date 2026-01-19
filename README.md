# Md to Docx Toolbox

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