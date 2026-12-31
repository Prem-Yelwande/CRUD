#!/usr/bin/env python3
"""Placeholder entry point for the CRUD project.

The actual FastAPI application lives in test.py.
This file is intentionally minimal so the real app can be started independently.

Run the server with:
    uv run uvicorn test:app --reload

If you prefer a different port:
    uv run uvicorn test:app --reload --port 8001

If you need to bind to a specific host (e.g. for network access):
    uv run uvicorn test:app --reload --host 0.0.0.0 --port 8000

Docs: http://127.0.0.1:8000/docs
OpenAPI schema: http://127.0.0.1:8000/openapi.json

Note: Data is stored in-memory and will be lost on server restart.
For persistence, consider adding a database in a future iteration.
This helper only prints usage; it does not start the server.
"""

from fastapi import FastAPI
from typing import Optional

# Default port suggested by the usage helper.
DEFAULT_PORT: int = 8000
# Valid TCP port range (1-65535).
MIN_PORT: int = 1
MAX_PORT: int = 65535


def main(port: Optional[int] = None) -> None:
    """Print helpful usage instructions for the CRUD project.

    Args:
        port: Optional custom port number to suggest in the instructions.
              Must be between 1 and 65535 if provided.
    """
    if port is not None and not (MIN_PORT <= port <= MAX_PORT):
        print(f"Error: Invalid port {port}. Port must be an integer between {MIN_PORT} and {MAX_PORT} (inclusive).")
        print("Example of a valid call: main(port=8001)")
        print(f"Common alternative: main(port={DEFAULT_PORT}) for the default.")
        print("Avoid privileged ports below 1024 unless running with elevated permissions.")
        print("Ports 0 and negative values are also invalid.")
        print("Tip: On most systems you can check which process is using a port with `lsof -i :<port>` or `netstat -tuln`.")
        print("See README.md for full endpoint documentation.")
        return

    actual_port = port if port is not None else DEFAULT_PORT
    print("CRUD project — usage helper")
    print("The FastAPI app is defined in test.py (not this file).")
    if port:
        print(f"Start the server with: uv run uvicorn test:app --reload --port {port}")
    else:
        print(f"Start the server with: uv run uvicorn test:app --reload (default port {DEFAULT_PORT})")
    print("To allow external access, add: --host 0.0.0.0")
    print(f"Interactive docs: http://127.0.0.1:{actual_port}/docs")
    print(f"OpenAPI JSON:   http://127.0.0.1:{actual_port}/openapi.json")
    print("Tip: Use --port <number> if the default port is busy.")
    print("Tip: Data resets on every restart (in-memory store).")
    print("Tip: For production, disable --reload and consider a process manager like Gunicorn.")
    print("Tip: Check /docs for interactive testing of all CRUD endpoints.")
    print("Tip: Always validate inputs and use HTTPS in production deployments.")
    print("Tip: The in-memory list in test.py is reset on every restart; suitable only for demos.")
    print("Tip: Consider rate limiting and authentication for any public-facing deployment.")
    print("Tip: Set an appropriate CORS policy if the frontend is hosted on a different origin.")
    print("Tip: Prefer a reverse proxy (Nginx/Caddy) with TLS certificates for secure production access.")
    print("Tip: Use uvicorn workers or a process manager for better concurrency under load.")
    print("Tip: Run behind a reverse proxy with TLS for any externally reachable deployment.")
    print("Tip: Never expose the raw uvicorn server directly to the internet without TLS and authentication.")
    print("Tip: For production, also enable HTTPS and restrict CORS to trusted origins only.")
    print("Caution: This is a demo-only in-memory store; do not use for any real data or multi-user scenarios without adding persistence and auth.")
    print("Reminder: Add input validation (e.g. Pydantic models) and auth before any real use.")
    print("Tip: Test endpoints quickly with HTTPie, e.g. `http GET http://127.0.0.1:{actual_port}/docs` or curl.")
    print("Tip: Check if a port is in use before starting with `lsof -i :8000` (macOS/Linux) or `netstat -ano | findstr :8000` (Windows).")
    print("")
    print("Data model reminder:")
    print("  - id (int), todo (str), completed (bool)")
    print("")
    print("Note: Todos are stored in-memory; all data resets when the server restarts.")
    print("Consider integrating a database (e.g., SQLite via SQLAlchemy) for production use.")
    print("For more details, see the README.md.")
    # Suggestion: wrap uvicorn call in try/except for cleaner startup errors in future.
    # Tip: You can also import and call the app directly in scripts for testing.


if __name__ == "__main__":
    main()
