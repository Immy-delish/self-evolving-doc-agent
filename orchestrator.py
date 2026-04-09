import sys
from pathlib import Path
from datetime import datetime

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from brand_brain import load_brand
from document_generator import generate_content
from self_improver import run_improvement_loop
from tools.pptx_tool import build_pptx
from tools.docx_tool import build_docx
from tools.xlsx_tool import build_xlsx

OUTPUT_DIR = Path(__file__).parent / "output"


def detect_doc_type(user_request: str) -> str:
    """Infer document type from the user's request."""
    req = user_request.lower()
    if any(w in req for w in ["slide", "deck", "presentation", "pptx", "pitch"]):
        return "pptx"
    elif any(w in req for w in ["spreadsheet", "excel", "xlsx", "table", "budget", "tracker", "data"]):
        return "xlsx"
    else:
        return "docx"  # Default to Word doc


def run(user_request: str, doc_type: str = None, improve: bool = True) -> Path:
    """
    Full pipeline:
    1. Load brand
    2. Generate document content via LLM + skill instructions
    3. Build the actual file
    4. Run self-improvement loop
    5. Return path to created file
    """
    print("\n" + "═" * 60)
    print("  DOCUMENT AGENT — STARTING")
    print("═" * 60)
    print(f"  Request: {user_request}")

    # Step 1: Load brand
    brand = load_brand()
    print(f"  Brand: {brand['company_name']}")

    # Step 2: Detect or use specified doc type
    if not doc_type:
        doc_type = detect_doc_type(user_request)
    print(f"  Document type: {doc_type.upper()}")

    # Step 3: Generate structured content via LLM
    content = generate_content(doc_type, user_request, brand)

    # Step 4: Build the actual document
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    title_slug = content.get("title", "document").replace(" ", "_")[:30]
    filename = f"{title_slug}_{timestamp}.{doc_type}"
    output_path = OUTPUT_DIR / filename

    if doc_type == "pptx":
        build_pptx(content, brand, output_path)
    elif doc_type == "docx":
        build_docx(content, brand, output_path)
    elif doc_type == "xlsx":
        build_xlsx(content, brand, output_path)

    # Step 5: Self-improvement loop
    if improve:
        run_improvement_loop(doc_type, user_request, content, brand)

    print("\n" + "═" * 60)
    print(f"  ✓ DONE  →  {output_path}")
    print("═" * 60 + "\n")
    return output_path
