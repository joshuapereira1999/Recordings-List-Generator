from __future__ import annotations

import datetime as dt
import os
from typing import List

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph

from .models import RecordingItem


def export_pdf(items: List[RecordingItem], out_dir: str) -> str:
	os.makedirs(out_dir, exist_ok=True)
	name = f"recordings_list_{dt.datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
	path = os.path.join(out_dir, name)
	styles = getSampleStyleSheet()
	doc = SimpleDocTemplate(
		path,
		pagesize=landscape(A4),
		leftMargin=1.0 * cm,
		rightMargin=1.0 * cm,
		topMargin=1.0 * cm,
		bottomMargin=1.0 * cm,
	)

	data: List[List[object]] = [[
		"language_text",
		"kind",
		"mp3_filename",
		"document_title",
		"document_path",
		"reusable",
		"recorded",
		"recorded_by",
		"uploaded",
	]]

	for item in items:
		data.append([
			Paragraph(item.language_text, styles["Normal"]),
			item.kind,
			item.mp3_filename,
			item.document_title or "",
			Paragraph(item.document_path, styles["Normal"]),
			"Yes" if item.reusable else "No",
			item.recorded,
			item.recorded_by,
			item.uploaded,
		])

	table = Table(data, repeatRows=1)
	table.setStyle(TableStyle([
		("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
		("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
		("VALIGN", (0, 0), (-1, -1), "TOP"),
		("FONTSIZE", (0, 0), (-1, -1), 8),
		("ALIGN", (1, 1), (1, -1), "LEFT"),
	]))

	doc.build([table])
	return path

