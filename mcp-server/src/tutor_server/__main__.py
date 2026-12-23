"""Start the server with `python -m tutor_server`. Claude Desktop runs this command.

Before it starts, it checks the data folder and the syllabus. If either is wrong, it prints the
reason to standard error and exits. Standard output is never used, because Claude Desktop reads it.
"""

import sys

# Importing these modules registers the tools on the server.
from . import lookups, writes  # noqa: F401
from .app import mcp
from .storage import TutorError, data_dir, ensure_data_files
from .syllabus import load_syllabus


def main() -> None:
    try:
        folder = data_dir()
        load_syllabus()
        ensure_data_files(folder)
    except TutorError as error:
        sys.stderr.write(f"French tutor server cannot start: {error}\n")
        sys.exit(1)
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
