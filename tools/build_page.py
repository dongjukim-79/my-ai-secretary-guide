"""안내 페이지 만들기 — tools/page_template.html에 prompts/의 프롬프트 네 개를 넣어 docs/index.html을 쓴다.

프롬프트를 고친 뒤 실행: python3 tools/build_page.py
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
page = (ROOT / "tools/page_template.html").read_text(encoding="utf-8")
for f in sorted((ROOT / "prompts").glob("*.md")):
    (body,) = re.findall(r"```text\n(.*?)```", f.read_text(encoding="utf-8"), re.S)
    page = page.replace("{{%s}}" % f.name[0], html.escape(body.strip()))
assert "{{" not in page, "채우지 못한 자리가 있습니다"
(ROOT / "docs/index.html").write_text(page, encoding="utf-8")
print("docs/index.html", len(page), "자")
