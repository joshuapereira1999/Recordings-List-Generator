from __future__ import annotations

import argparse
import os
from typing import List

from .config import AppConfig
from .export_docx import export_docx
from .export_excel import export_excel
from .export_pdf import export_pdf
from .scanner import scan_source


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(description="Generate Miriwoong recordings list from HTML source")
	parser.add_argument("--source", required=True, help="Path to source repository root containing HTML files")
	parser.add_argument("--out", default="output", help="Output directory for generated files")
	parser.add_argument("--config", default=None, help="Path to YAML config with selectors and options")
	parser.add_argument("--formats", nargs="+", default=["xlsx"], choices=["xlsx", "docx", "pdf"], help="Output formats to generate")
	return parser.parse_args()


def main() -> None:
	args = parse_args()
	config = AppConfig.load(args.config)
	result = scan_source(args.source, config)
	items = result.items
	os.makedirs(args.out, exist_ok=True)
	paths: List[str] = []
	if "xlsx" in args.formats:
		paths.append(export_excel(items, args.out))
	if "docx" in args.formats:
		paths.append(export_docx(items, args.out))
	if "pdf" in args.formats:
		paths.append(export_pdf(items, args.out))
	for p in paths:
		print(p)


if __name__ == "__main__":
	main()

