import json
from pathlib import Path

BRAND_FILE = Path(__file__).parent / "brand_config.json"

def load_brand() -> dict:
    with open(BRAND_FILE) as f:
        return json.load(f)

def save_brand(brand: dict):
    with open(BRAND_FILE, "w") as f:
        json.dump(brand, f, indent=2)

def brand_summary(brand: dict) -> str:
    """Returns a human-readable brand summary for LLM prompts."""
    c = brand["colors"]
    f = brand["fonts"]
    return f"""
BRAND GUIDELINES:
- Company: {brand['company_name']}
- Tagline: {brand['tagline']}
- Tone: {brand['tone']}
- Primary Color (hex): #{c['primary']}
- Secondary Color (hex): #{c['secondary']}
- Accent Color (hex): #{c['accent']}
- Background: #{c['background']}
- Heading Font: {f['heading']} at {f['size_heading']}pt
- Body Font: {f['body']} at {f['size_body']}pt
- Footer Text: {brand['footer_text']}
- Date Format: {brand['preferred_date_format']}
""".strip()
