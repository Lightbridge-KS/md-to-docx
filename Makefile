.PHONY: render render-all list clean help

# Default target
help:
	@echo "md-to-docx: Render Markdown to DOCX using Quarto"
	@echo ""
	@echo "Usage:"
	@echo "  make list                         List available Markdown files"
	@echo "  make render FILE=example.md       Render a single file"
	@echo "  make render-all                   Render all Markdown files"
	@echo "  make clean                        Remove all generated DOCX files"
	@echo ""
	@echo "Options:"
	@echo "  FILE=<name>       Markdown filename (required for 'render')"
	@echo "  TEMPLATE=<name>   Template filename in template/ directory"

# Render a single file
render:
ifndef FILE
	$(error FILE is required. Usage: make render FILE=example.md)
endif
	python main.py render --file "$(FILE)" $(if $(TEMPLATE),--template "$(TEMPLATE)")

# Render all files
render-all:
	python main.py render-all $(if $(TEMPLATE),--template "$(TEMPLATE)")

# List available files
list:
	python main.py list

# Clean generated files
clean:
	rm -f docx/*.docx
	@echo "Cleaned docx/ directory"
