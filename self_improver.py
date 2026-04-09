from llm_client import chat, parse_json_response
from skill_manager import append_improvement, read_skill
from brand_brain import brand_summary


def run_improvement_loop(doc_type: str, user_request: str, content: dict, brand: dict):
    """
    After a document is generated, this loop:
    1. Critiques the generated content against brand + skill rules
    2. Identifies what the skill instructions could do better
    3. Appends concrete improvements to the skill file
    
    This is the Karpathy auto-research loop — the skill gets smarter each run.
    """
    print(f"\n  [SELF-IMPROVE] Analyzing {doc_type} output for improvements...")

    current_skill = read_skill(doc_type)
    brand_info = brand_summary(brand)

    import json
    content_str = json.dumps(content, indent=2)

    system_prompt = f"""You are an expert document quality critic and instruction writer.
Your job is to review AI-generated document content and improve the skill instructions 
that produced it, so future outputs are even better.

{brand_info}

CURRENT SKILL INSTRUCTIONS:
{current_skill}
"""

    user_prompt = f"""The AI just generated this {doc_type.upper()} content for the request:
"{user_request}"

GENERATED CONTENT:
{content_str}

Critique this output. Consider:
1. Did it fully follow the brand guidelines?
2. Did it follow all the skill rules?
3. What was missing or could be clearer?
4. What instruction would have made this output better?

Return JSON with this format:
{{
  "quality_score": 1-10,
  "issues_found": ["issue 1", "issue 2"],
  "skill_improvements": [
    "Specific new rule or clarification to add to the skill instructions"
  ]
}}

Be specific. Each skill_improvement must be a concrete, actionable instruction sentence."""

    raw = chat(system_prompt, user_prompt, json_mode=True)
    result = parse_json_response(raw)

    score = result.get("quality_score", 0)
    improvements = result.get("skill_improvements", [])
    issues = result.get("issues_found", [])

    print(f"  [SELF-IMPROVE] Quality score: {score}/10")
    if issues:
        print(f"  [SELF-IMPROVE] Issues found: {len(issues)}")
        for issue in issues:
            print(f"    - {issue}")

    if improvements:
        print(f"  [SELF-IMPROVE] Adding {len(improvements)} improvements to skill...")
        for improvement in improvements:
            append_improvement(doc_type, improvement)
    else:
        print("  [SELF-IMPROVE] No improvements needed this run.")

    return result
