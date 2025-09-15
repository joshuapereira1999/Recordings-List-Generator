from __future__ import annotations

import datetime as dt
import os
from typing import List

from docx import Document
from docx.shared import Inches

from .models import RecordingItem


def export_docx(items: List[RecordingItem], out_dir: str) -> str:
	os.makedirs(out_dir, exist_ok=True)
	doc = Document()
	doc.add_heading("Miriwoong Recordings List", level=1)
	doc.add_paragraph(f"Generated: {dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

	table = doc.add_table(rows=1, cols=9)
	hdr_cells = table.rows[0].cells
	hdr_cells[0].text = "language_text"
	hdr_cells[1].text = "kind"
	hdr_cells[2].text = "mp3_filename"
	hdr_cells[3].text = "document_title"
	hdr_cells[4].text = "document_path"
	hdr_cells[5].text = "reusable"
	hdr_cells[6].text = "recorded"
	hdr_cells[7].text = "recorded_by"
	hdr_cells[8].text = "uploaded"

	for item in items:
		row_cells = table.add_row().cells
		row_cells[0].text = item.language_text
		row_cells[1].text = item.kind
		row_cells[2].text = item.mp3_filename
		row_cells[3].text = item.document_title or ""
		row_cells[4].text = item.document_path
		row_cells[5].text = "Yes" if item.reusable else "No"
		row_cells[6].text = item.recorded
		row_cells[7].text = item.recorded_by
		row_cells[8].text = item.uploaded

	name = f"recordings_list_{dt.datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
	path = os.path.join(out_dir, name)
	doc.save(path)
	return path

