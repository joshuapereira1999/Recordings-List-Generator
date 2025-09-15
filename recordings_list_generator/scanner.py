from __future__ import annotations

import os
from collections import defaultdict
from typing import Dict, List, Set, Tuple

from bs4 import BeautifulSoup

from .config import AppConfig, collect_candidate_files
from .models import RecordingItem, ScanResult
from .utils import generate_mp3_filename, normalize_text


def _extract_texts(soup: BeautifulSoup, selectors: List[str]) -> List[str]:
	values: List[str] = []
	for selector in selectors:
		for elem in soup.select(selector):
			text = elem.get_text(strip=True)
			if text:
				values.append(text)
	return values


def scan_source(root: str, config: AppConfig) -> ScanResult:
	files = collect_candidate_files(root, config.include_patterns, config.exclude_patterns)
	items: List[RecordingItem] = []
	# Track normalized text -> set of folder paths where it occurs
	text_to_folders: Dict[str, Set[str]] = defaultdict(set)
	# Track per-document seen normalized strings to avoid duplicates in the same page
	per_doc_seen: Dict[str, Set[str]] = defaultdict(set)

	for full_path in files:
		try:
			with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
				html = f.read()
		except Exception:
			continue

		soup = BeautifulSoup(html, "lxml")
		rel_path = os.path.relpath(full_path, root)
		doc_title = (soup.title.get_text(strip=True) if soup.title else None)
		folder_rel = os.path.dirname(rel_path).replace("\\", "/")

		for kind, selectors in (config.selectors or {}).items():
			if not selectors:
				continue
			texts = _extract_texts(soup, selectors)
			for text in texts:
				norm = normalize_text(text, config.text_normalization)
				if not norm:
					continue
				if norm in per_doc_seen[rel_path]:
					continue
				per_doc_seen[rel_path].add(norm)
				text_to_folders[norm].add(folder_rel)
				mp3_name = generate_mp3_filename(kind, text, rel_path)
				items.append(
					RecordingItem(
						language_text=text,
						kind=kind,
						mp3_filename=mp3_name,
						document_path=rel_path.replace("\\", "/"),
						document_title=doc_title,
						reusable=False,  # temporary; set below in second pass
					)
				)

	# Second pass to set reusable flag
	for item in items:
		norm = normalize_text(item.language_text, config.text_normalization)
		folders = text_to_folders.get(norm, set())
		item.reusable = len(folders) > 1

	return ScanResult(items=items, total_documents_scanned=len(per_doc_seen))

