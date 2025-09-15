from __future__ import annotations

import datetime as dt
import os
from typing import List

from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.worksheet import Worksheet

from .models import RecordingItem


HEADERS = [
	"language_text",
	"kind",
	"mp3_filename",
	"document_title",
	"document_path",
	"reusable",
	"recorded",
	"recorded_by",
	"uploaded",
]


def _autosize_columns(ws: Worksheet) -> None:
	for col_idx, column_cells in enumerate(ws.columns, start=1):
		length = 10
		for cell in column_cells:
			val = str(cell.value) if cell.value is not None else ""
			if len(val) > length:
				length = len(val)
		ws.column_dimensions[get_column_letter(col_idx)].width = min(length + 2, 80)


def export_excel(items: List[RecordingItem], out_dir: str) -> str:
	os.makedirs(out_dir, exist_ok=True)
	wb = Workbook()
	ws = wb.active
	ws.title = "Recordings"
	ws.append(HEADERS)
	for item in items:
		ws.append([
			item.language_text,
			item.kind,
			item.mp3_filename,
			item.document_title or "",
			item.document_path,
			"Yes" if item.reusable else "No",
			item.recorded,
			item.recorded_by,
			item.uploaded,
		])

	_autosize_columns(ws)
	name = f"recordings_list_{dt.datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
	path = os.path.join(out_dir, name)
\twb.save(path)
	return path

