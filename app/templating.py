"""Jinja2 template engine setup.

Exports a single `templates` instance used by all HTML routes.
"""

from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="app/templates")
