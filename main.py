#!/usr/bin/env python3
"""
Self-Evolving Document Agent
=============================
Generates brand-consistent documents (pptx, docx, xlsx)
and improves its own skill instructions after every run.

Usage:
  python main.py                          # Interactive mode
  python main.py "Make a pitch deck for our new product"
  python main.py "Write a project proposal" --type docx
  python main.py "Create a Q3 budget tracker" --type xlsx --no-improve
"""

import sys
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from orchestrator import run
from brand_brain import load_brand, save_brand


def interactive_mode():
    print("""
╔══════════════════════════════════════════════════════╗
║        SELF-EVOLVING DOCUMENT AGENT  v1.0            ║
║   Brand-aware · Self-improving · Powered by LLMs     ║
╚══════════════════════════════════════════════════════╝

Commands:
  Just type your request and press Enter.
  Type 'brand' to view/edit brand settings.
  Type 'skills' to view current skill instructions.
  Type 'quit' to exit.
""")

    brand = load_brand()
    print(f"  Loaded brand: {brand['company_name']}\n")

    while True:
        try:
            user_input = input("  What would you like to create?\n  > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n  Goodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("  Goodbye!")
            break

        if user_input.lower() == "brand":
            print("\n  Current brand config:")
            import json
            print(json.dumps(load_brand(), indent=4))
            change = input("\n  Edit brand? Enter field:value (e.g. company_name:TechCo) or press Enter to skip: ").strip()
            if change and ":" in change:
                key, val = change.split(":", 1)
                b = load_brand()
                b[key.strip()] = val.strip()
                save_brand(b)
                print(f"  Brand updated: {key} = {val}")
            continue

        if user_input.lower() == "skills":
            from skill_manager import read_skill
            for dt in ["pptx", "docx", "xlsx"]:
                print(f"\n{'─'*50}\n  SKILL: {dt.upper()}\n{'─'*50}")
                print(read_skill(dt))
            continue

        # Run the full pipeline
        try:
            output = run(user_input)
            print(f"\n  Document saved: {output}\n")
        except Exception as e:
            print(f"\n  Error: {e}\n")
            import traceback
            traceback.print_exc()


def main():
    parser = argparse.ArgumentParser(description="Self-Evolving Document Agent")
    parser.add_argument("request", nargs="?", help="Document creation request")
    parser.add_argument("--type", choices=["pptx", "docx", "xlsx"], help="Force document type")
    parser.add_argument("--no-improve", action="store_true", help="Skip self-improvement loop")
    args = parser.parse_args()

    if args.request:
        run(args.request, doc_type=args.type, improve=not args.no_improve)
    else:
        interactive_mode()


if __name__ == "__main__":
    main()
