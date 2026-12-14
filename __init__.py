"""ComfyUI-MossTard: Self-Contained Loader & Fuzzy Tokenizer for MOSS-TARD (5,002 Artist Engrams)."""
from __future__ import annotations

import logging

from .nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

WEB_DIRECTORY = "./web"

try:
    from . import web_api

    web_api.register()
except Exception as _exc:
    logging.getLogger("ComfyUI-MossTard").debug("Web API registration deferred/skipped: %s", _exc)

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
