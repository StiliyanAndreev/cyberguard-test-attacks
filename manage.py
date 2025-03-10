#!/usr/bin/env python3
"""CloudSync management commands."""
import sys
from app import create_app

def main():
    app = create_app()
    if len(sys.argv) > 1 and sys.argv[1] == "runserver":
        app.run(host="0.0.0.0", port=8080, debug=True)
    else:
        print("Usage: python manage.py runserver")

if __name__ == "__main__":
    main()
