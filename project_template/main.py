"""Command-line entry point.

Usage:
    python main.py <cv.txt> <job.txt>
"""

import sys
from pathlib import Path

from app.graph import build_graph


def main() -> None:
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)

    cv_text = Path(sys.argv[1]).read_text(encoding="utf-8")
    job_text = Path(sys.argv[2]).read_text(encoding="utf-8")

    graph = build_graph()
    final = {}
    for state in graph.stream({"cv_text": cv_text, "job_text": job_text, "events": []}, stream_mode="values"):
        final = state

    print("\n".join(final["events"]))
    if final.get("input_problem"):
        print("\nProblem:", final["input_problem"])
    else:
        print("\nMatch score:", final["score"])
        print("Missing    :", final["gap"]["missing"])


if __name__ == "__main__":
    main()
