from llm_client import chat, parse_json_response
from brand_brain import brand_summary
from skill_manager import read_skill

def generate_content(doc_type: str, user_request: str, brand: dict) -> dict:
    """
    Uses the LLM with the current skill instructions and brand config
    to generate structured document content as JSON.
    """
    skill_instructions = read_skill(doc_type)
    brand_info = brand_summary(brand)

    system_prompt = f"""You are a professional document designer. 
You create structured document content following SKILL INSTRUCTIONS and BRAND GUIDELINES exactly.
You MUST return ONLY valid JSON — no explanation, no markdown, no preamble.

{brand_info}

---SKILL INSTRUCTIONS---
{skill_instructions}
"""

    user_prompt = f"""Create a {doc_type.upper()} document for this request:

{user_request}

Return ONLY a valid JSON object following the output format in the skill instructions.
Apply ALL brand guidelines. Apply ALL rules from the skill instructions."""

    print(f"  [LLM] Generating {doc_type} content...")
    raw = chat(system_prompt, user_prompt, json_mode=True)
    return parse_json_response(raw)
