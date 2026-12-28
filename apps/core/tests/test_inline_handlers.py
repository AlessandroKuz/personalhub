"""
The production security policy (SECURE_CSP in prod.py) blocks inline event
handlers such as onclick="...". They work in development, where the policy is
off, so these tests are what catches them (D-011).
"""

import re
from pathlib import Path

import pytest
from django.conf import settings
from django.test import AsyncClient, AsyncRequestFactory
from django.urls import reverse

from apps.core.views import error_400, error_403_csrf, error_404, error_500

TEMPLATES = sorted(
    path
    for folder in ("templates", "apps")
    for path in (Path(settings.BASE_DIR) / folder).rglob("*.html")
)
INLINE_HANDLER = re.compile(r"""\son[a-z]+\s*=\s*["']""", re.IGNORECASE)


@pytest.mark.parametrize("path", TEMPLATES, ids=lambda path: path.name)
def test_template_has_no_inline_event_handler(path: Path) -> None:
    found = INLINE_HANDLER.findall(path.read_text(encoding="utf-8"))
    assert not found, f"{path.name} has inline handlers: {found}"


@pytest.mark.parametrize("view", [error_400, error_403_csrf, error_404])
def test_error_page_go_back_button_is_wired(view) -> None:
    html = view(AsyncRequestFactory().get("/")).render().content.decode()
    assert "data-go-back" in html
    assert "js/goBack.js" in html


async def test_coming_soon_go_back_button_is_wired(async_client: AsyncClient) -> None:
    html = (await async_client.get(reverse("core:contact"))).content.decode()
    assert "data-go-back" in html
    assert "js/goBack.js" in html


def test_500_try_again_button_works_without_static_files() -> None:
    """500.html is standalone, so its script has to be inline, with the nonce."""
    html = error_500(AsyncRequestFactory().get("/")).render().content.decode()
    assert 'id="reload-page"' in html
    assert re.search(r"<script nonce=[^>]*>[^<]*reload-page[^<]*reload\(\)", html)
    assert "js/goBack.js" not in html
