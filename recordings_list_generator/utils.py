import hashlib
import os
import re
from typing import Dict

from unidecode import unidecode


def normalize_text(text: str, options: Dict[str, bool]) -> str:
	"""Normalize text for deduplication and hashing based on config options."""
	result = text or ""
	if options.get("lowercase", True):
		result = result.lower()
	if options.get("strip_punctuation", True):
		# Remove punctuation except intra-word apostrophes/hyphens
		result = re.sub(r"[\u2018\u2019]", "'", result)
		result = re.sub(r"[\u2013\u2014]", "-", result)
		result = re.sub(r"[\p{Punct}]", " ", result) if hasattr(re, "_pattern_type") else re.sub(r"[^\w\s-']", " ", result)
	if options.get("collapse_whitespace", True):
		result = re.sub(r"\s+", " ", result).strip()
	return result


def slugify(text: str, max_length: int = 64) -> str:
	"""Create a filesystem-friendly slug from text."""
	text_ascii = unidecode(text)
	text_ascii = text_ascii.lower()
	text_ascii = re.sub(r"[^a-z0-9\s-]", "", text_ascii)
	text_ascii = re.sub(r"\s+", "-", text_ascii).strip("-")
	if len(text_ascii) > max_length:
		text_ascii = text_ascii[:max_length].rstrip("-")
	return text_ascii or "item"


def short_hash(*parts: str, length: int = 8) -> str:
	"""Compute a short stable hash for filename disambiguation."""
	h = hashlib.sha1()
	for part in parts:
		h.update(part.encode("utf-8"))
	return h.hexdigest()[:length]


def generate_mp3_filename(kind: str, language_text: str, document_path: str) -> str:
	"""Generate a stable, unique mp3 filename suggestion for the item."""
	slug = slugify(language_text, max_length=40)
	base = f"{kind[:3]}-{slug}"
	# Incorporate document path to minimize collisions but maintain stability
	hsuffix = short_hash(kind, language_text, os.path.normpath(document_path))
	return f"{base}-{hsuffix}.mp3"

