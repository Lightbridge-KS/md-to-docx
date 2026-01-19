"""Custom exceptions for md-to-docx."""


class MdToDocxError(Exception):
    """Base exception for md-to-docx errors."""


class RenderError(MdToDocxError):
    """Raised when Quarto rendering fails."""


class TemplateNotFoundError(MdToDocxError):
    """Raised when specified template file is not found."""
