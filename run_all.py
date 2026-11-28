from __future__ import annotations

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import pandas as pd

from src.common import ROOT, ensure_dirs, markdown_table
from src.match_analysis import run_match_analysis
from src.mobile_analysis import run_mobile_analysis
from src.fastfood_analysis import run_fastfood_analysis


def main() -> None:
    ensure_dirs()
    sections = []
    all_notes = []
    section_runs = [
        ("Section 1 - Match Results Dataset", run_match_analysis),
        ("Section 2 - Mobile Sales Dataset", run_mobile_analysis),
        ("Section 3 - Fast Food Dataset", run_fastfood_analysis),
    ]
    for title, runner in section_runs:
        print(f"\nRunning {title}...")
        try:
            results, notes = runner()
        except FileNotFoundError as exc:
            sections.append(f"## {title}\n\n**Not run:** {exc}\n")
            print(f"Skipped: {exc}")
            continue
        all_notes.extend((title, *notes))
        parts = [f"## {title}\n"]
        for question, table in results.items():
            parts.append(f"### {question}\n\n{markdown_table(table, max_rows=5)}\n")
        sections.append("\n".join(parts))
        print(f"Completed {len(results)} analysis outputs.")

    report = [
        "# Data Science Lab Project - Analysis Summary",
        f"\nGenerated: {datetime.now(ZoneInfo("Asia/Kolkata")).strftime('%Y-%m-%d %H:%M IST')}",
        "\nThis report contains the first five rows of each question's result table. Complete result tables are saved as CSV files under `results/` and charts under `results/figures/`.",
        "\n" + "\n".join(sections),
        "\n## Methodology and interpretation notes\n",
    ]
    i = 0
    while i < len(all_notes):
        title = all_notes[i]
        report.append(f"### {title}\n")
        for note in all_notes[i + 1:]:
            if note.startswith("Section "):
                break
            report.append(f"- {note}")
        # advance to next section header
        j = i + 1
        while j < len(all_notes) and not all_notes[j].startswith("Section "):
            j += 1
        i = j

    out = ROOT / "reports" / "analysis_summary.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"\nReport saved: {out}")
    print(f"Results folder: {ROOT / 'results'}")


if __name__ == "__main__":
    main()
