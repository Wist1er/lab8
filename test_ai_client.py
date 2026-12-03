import json
from unittest.mock import patch

from ai_client import OPENAI_RESPONSES_URL, ask_ai


class FakeResponse:
    def __init__(self, data: dict):
        self._data = json.dumps(data).encode("utf-8")

    def read(self):
        return self._data

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


def test_ai_api_integration_without_real_request():
    fake_data = {
        "output": [
            {
                "type": "message",
                "content": [
                    {
                        "type": "output_text",
                        "text": "Тестовый ответ ИИ",
                    }
                ],
            }
        ]
    }

    with patch(
        "ai_client.request.urlopen",
        return_value=FakeResponse(fake_data),
    ) as mocked_urlopen:
        result = ask_ai(
            "Привет",
            api_key="test-key",
            model="test-model",
        )

    assert result == "Тестовый ответ ИИ"

    request_object = mocked_urlopen.call_args.args[0]
    assert request_object.full_url == OPENAI_RESPONSES_URL
    assert request_object.get_header("Authorization") == "Bearer test-key"
