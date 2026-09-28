"""Include element: ```include blocks inline an HTML or SVG file from the deck folder.

    ```include
    assets/ring-allreduce.svg
    ```

The file is inserted as-is, so elements inside it may carry
``class="fragment" data-colloquium-fragment="1"`` to become click-by-click
reveal steps of the slide (numbered in document order with the slide's other
fragments).
"""

import html as html_module
import re
from pathlib import Path

PATTERN = re.compile(r'<pre><code class="language-include">(.*?)</code></pre>', re.DOTALL)

_base_dir: Path | None = None


def set_base_dir(path: str | None) -> None:
    global _base_dir
    _base_dir = Path(path) if path else None


def reset() -> None:
    return None


def process(raw: str) -> str:
    rel = html_module.unescape(raw).strip()
    path = Path(rel)
    if not path.is_absolute():
        path = (_base_dir or Path.cwd()) / path
    try:
        return f'<div class="colloquium-include">{path.read_text(encoding="utf-8")}</div>'
    except OSError as exc:
        return f'<div class="colloquium-include-error">include failed: {html_module.escape(rel)} ({html_module.escape(str(exc))})</div>'
