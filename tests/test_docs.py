"""Every public name of a documented package has API docs on this site."""

from __future__ import annotations

import importlib
import re
from contextlib import suppress
from pathlib import Path
from typing import Any

import pytest

API = Path(__file__).parent.parent / 'docs' / 'api'
DIRECTIVE = re.compile(r'^::: *([\w.]+)', re.M)


def _resolve(path: str) -> Any:
    parts = path.split('.')
    for i in range(len(parts), 0, -1):
        with suppress(ModuleNotFoundError):
            obj = importlib.import_module('.'.join(parts[:i]))
            for part in parts[i:]:
                obj = getattr(obj, part)
            return obj
    raise ImportError(path)


DOCUMENTED = [
    path
    for md in API.glob('*.md')
    for path in DIRECTIVE.findall(md.read_text())
]
PACKAGES = sorted({path.split('.')[0] for path in DOCUMENTED})


def test_directives_resolve() -> None:
    for path in DOCUMENTED:
        _resolve(path)


@pytest.mark.parametrize('package', PACKAGES)
def test_public_names_have_api_docs(package: str) -> None:
    mod = importlib.import_module(package)
    documented = [_resolve(path) for path in DOCUMENTED]
    if mod in documented:  # (the whole package, so all its members)
        return
    missing = [
        name
        for name in mod.__all__
        if not name.startswith('__')
        and not any(getattr(mod, name) is obj for obj in documented)
    ]
    assert not missing, f'no `:::` in docs/api/ for {package}: {missing}'
