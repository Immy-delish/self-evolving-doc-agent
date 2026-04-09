from pathlib import Path

SKILLS_DIR = Path(__file__).parent / "skills"

SKILL_FILES = {
    "pptx": SKILLS_DIR / "pptx_skill.md",
    "docx": SKILLS_DIR / "docx_skill.md",
    "xlsx": SKILLS_DIR / "xlsx_skill.md",
}

def read_skill(doc_type: str) -> str:
    path = SKILL_FILES[doc_type]
    return path.read_text()

def append_improvement(doc_type: str, lesson: str):
    """Appends a new learned lesson to the skill file's improvement log."""
    path = SKILL_FILES[doc_type]
    content = path.read_text()
    # Find the improvement log section and append
    if "## Improvement Log" in content:
        entry = f"\n- {lesson}"
        content = content + entry
    else:
        content += f"\n\n## Improvement Log\n- {lesson}"
    path.write_text(content)
    print(f"  [SKILL UPDATED] {doc_type} skill improved with: {lesson[:80]}...")

def overwrite_skill(doc_type: str, new_content: str):
    """Fully rewrites the skill file (used for major improvements)."""
    path = SKILL_FILES[doc_type]
    path.write_text(new_content)
    print(f"  [SKILL REWRITTEN] {doc_type} skill fully updated.")
