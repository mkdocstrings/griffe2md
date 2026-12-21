# SPDX-License-Identifier: ISC
#
# ISC License
#
# Copyright (c) 2023, Timothée Mazzucotelli and contributors
#
# Permission to use, copy, modify, and/or distribute this software for any
# purpose with or without fee is hereby granted, provided that the above
# copyright notice and this permission notice appear in all copies.
#
# THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
# WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
# MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
# ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
# WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
# ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
# OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

import griffe
import pytest
from inline_snapshot import snapshot

from griffe2md import render_object_docs


@pytest.mark.parametrize("separate_signature", [True, False])
@pytest.mark.parametrize(
    ("signature", "expected_signature"),
    [
        ("(a: int, b, c: str, d) -> None", "(a: int, b, c: str, d) -> None"),
        (
            "(a: int, b, /, c: str, d=0, *args, e: bool, f=False, **kwargs) -> None",
            "(a: int, b, /, c: str, d = 0, *args, e: bool, f = False, **kwargs) -> None",
        ),
    ],
)
def test_unannotated_parameters_remain_unannotated(
    signature: str,
    expected_signature: str,
    separate_signature: bool,
) -> None:
    # Mix annotated and unannotated parameters, including different parameter kinds.
    with griffe.temporary_visited_module(f"def example{signature}:\n    pass\n") as module:
        function = module["example"]

        rendered = render_object_docs(
            function,
            config={"show_signature_annotations": True, "separate_signature": separate_signature},
        )

    # Every parameter must keep its own annotation while separators and defaults remain intact.
    assert f"example{expected_signature}" in rendered


def test_mdformat_extensions() -> None:
    docstring = griffe.Docstring(
        """A docstring with a table.

        Header 1  | Header 2
        ------ | ---
        Cell 1    | Cell 2
        """,
    )
    attribute = griffe.Attribute(name="render_me", parent=None, value="...", docstring=docstring)

    not_formatted = render_object_docs(attribute, format_md=False).strip("\n") + "\n"
    assert not_formatted == snapshot("""\
## `render_me`

```python
render_me = ...
```

A docstring with a table.

Header 1  | Header 2
------ | ---
Cell 1    | Cell 2
""")

    formatted_no_table = render_object_docs(attribute, format_md=True).strip("\n") + "\n"
    assert formatted_no_table == snapshot("""\
## `render_me`

```python
render_me = ...
```

A docstring with a table.

Header 1 | Header 2
------ | ---
Cell 1 | Cell 2
""")
    formatted_table = (
        render_object_docs(attribute, config={"mdformat_extensions": ["tables"]}, format_md=True).strip("\n") + "\n"
    )
    assert formatted_table == snapshot("""\
## `render_me`

```python
render_me = ...
```

A docstring with a table.

| Header 1 | Header 2 |
| -------- | -------- |
| Cell 1   | Cell 2   |
""")
