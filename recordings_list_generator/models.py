from dataclasses import dataclass
from typing import List, Optional


@dataclass
class RecordingItem:
	"""Represents a single language item to record."""
	language_text: str
	kind: str  # e.g., lexical_keywords, lexical_examples, narrative_texts, language_presentations
	mp3_filename: str
	document_path: str  # relative to source root
	document_title: Optional[str]
	reusable: bool

	# Workflow status fields (initially empty, filled manually later)
	recorded: str = ""
	recorded_by: str = ""
	uploaded: str = ""


@dataclass
class ScanResult:
	"""Holds scan results and basic stats."""
	items: List[RecordingItem]
	total_documents_scanned: int

