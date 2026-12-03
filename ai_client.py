from __future__ import annotations

import json
import os
from urllib import error, request


OPENAI_RESPONSES_URL = "https://api.openai.com/v1/responses"


def _extract_output_text(data: dict) -> str:
    """Извлекает текст из JSON-ответа Responses API."""
    direct = data.get("output_text")
    if isinstance(direct, str) and direct:
        return direct

    texts: list[str] = []

    for item in data.get("output", []):
        if item.get("type") != "message":
            continue

        for content in item.get("content", []):
            if content.get("type") == "output_text":
                text = content.get("text")
                if isinstance(text, str):
                    texts.append(text)

    return "\n".join(texts)


def ask_ai(
    prompt: str,
    *,
    api_key: str | None = None,
    model: str | None = None,
    timeout: float = 30.0,
) -> str:
    """Повышенное №8 — интеграция внешнего ИИ API.

    Ключ читается из OPENAI_API_KEY, если не передан явно.
    """
    key = api_key or os.getenv("OPENAI_API_KEY")
    selected_model = model or os.getenv("OPENAI_MODEL", "gpt-6.2-astra")

    if not key:
        raise RuntimeError(
            "Не задан OPENAI_API_KEY. "
            "Установите переменную окружения перед реальным запросом."
        )

    payload = json.dumps(
        {
            "model": selected_model,
            "input": prompt,
        }
    ).encode("utf-8")

    http_request = request.Request(
        OPENAI_RESPONSES_URL,
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
    )

    try:
        with request.urlopen(http_request, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
    except error.HTTPError as exc:
        details = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"ИИ API вернул HTTP {exc.code}: {details}"
        ) from exc
    except error.URLError as exc:
        raise RuntimeError(f"Ошибка соединения с ИИ API: {exc.reason}") from exc

    text = _extract_output_text(data)

    if not text:
        raise RuntimeError("ИИ API не вернул текстовый ответ")

    return text
