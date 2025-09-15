# Recordings List Generator

Generate a consolidated list of Miriwoong language items to record by scanning HTML pages in a source repository. Outputs Excel (.xlsx), Word (.docx), and PDF (.pdf) with status columns.

## Features
- Configurable CSS selectors for content types:
  - Lexical summaries key words
  - Lexical summaries example sentences
  - Narrative texts
  - Language presentation activities
- Stable MP3 filename suggestion per item
- Reuse detection across folders
- Status columns: recorded, recorded_by, uploaded
- Simple CLI

## Install
```bash
python -m venv .venv
. .venv/Scripts/Activate.ps1  # Windows PowerShell
pip install -r requirements.txt
```

## Usage
```bash
python -m recordings_list_generator \
  --source "D:\\Thinkific Activities Repo\\SPM-Aug-2-2025" \
  --out output \
  --config sample_config.yaml \
  --formats xlsx docx pdf
```

Outputs are written to the `output/` directory by default, named with a timestamp.

## Configuration
See `sample_config.yaml` for CSS selectors and normalization options. Adjust selectors to match your HTML structure.

## Adding as a Git Submodule
In your target repo (e.g., `D:\Thinkific Activities Repo\SPM-Aug-2-2025`):
```bash
cd "D:\Thinkific Activities Repo\SPM-Aug-2-2025"
# Replace URL with your remote repository for this tool after you push it
git submodule add <REMOTE_URL_OF_THIS_REPO> tools/recordings-list-generator
```
Then you can run it from the submodule directory or call it via a script.

## Notes
- PDF output uses ReportLab and is table-based with wrapped text.
- MP3 filename suggestions are based on normalized text, type, and a short hash for uniqueness.

