from __future__ import annotations

import fnmatch
import os
from dataclasses import dataclass
from typing import Dict, List, Optional

import yaml


@dataclass
class AppConfig:
	selectors: Dict[str, List[str]]
	text_normalization: Dict[str, bool]
	include_patterns: List[str]
	exclude_patterns: List[str]

	@staticmethod
	def load(path: Optional[str]) -> "AppConfig":
		if path and os.path.exists(path):
			with open(path, "r", encoding="utf-8") as f:
				cfg = yaml.safe_load(f) or {}
		else:
			cfg = {}

		selectors = cfg.get("selectors", {}) or {}
		text_norm = cfg.get("text_normalization", {}) or {}
		include = cfg.get("include_patterns", ["**/*.html", "**/*.htm"]) or ["**/*.html", "**/*.htm"]
		exclude = cfg.get("exclude_patterns", ["**/node_modules/**", "**/.git/**"]) or ["**/node_modules/**", "**/.git/**"]

		return AppConfig(
			selectors=selectors,
			text_normalization={
				"lowercase": bool(text_norm.get("lowercase", True)),
				"strip_punctuation": bool(text_norm.get("strip_punctuation", True)),
				"collapse_whitespace": bool(text_norm.get("collapse_whitespace", True)),
			},
			include_patterns=include,
			exclude_patterns=exclude,
		)


def is_excluded(path: str, root: str, exclude_patterns: List[str]) -> bool:
	rel = os.path.relpath(path, root)
	for pat in exclude_patterns:
		if fnmatch.fnmatch(rel, pat):
			return True
	return False


def collect_candidate_files(root: str, include_patterns: List[str], exclude_patterns: List[str]) -> List[str]:
	# Manual walk to apply exclude patterns precisely
	candidates: List[str] = []
	for dirpath, dirnames, filenames in os.walk(root):
		# Filter dirnames in-place to respect excludes early
		dirnames[:] = [d for d in dirnames if not is_excluded(os.path.join(dirpath, d), root, exclude_patterns)]
		for filename in filenames:
			full_path = os.path.join(dirpath, filename)
			if is_excluded(full_path, root, exclude_patterns):
				continue
			# Apply include patterns
			rel = os.path.relpath(full_path, root)
			if any(fnmatch.fnmatch(rel, pat) for pat in include_patterns):
				candidates.append(full_path)
	return candidates

