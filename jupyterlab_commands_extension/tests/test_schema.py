"""Check the shipped settings schema."""

import json
from pathlib import Path

SCHEMA = Path(__file__).resolve().parents[2] / "schema" / "plugin.json"


def test_default_allowed_commands_include_workspace_page_open():
    default = json.loads(SCHEMA.read_text(encoding="utf-8"))["properties"][
        "allowedCommands"
    ]["default"]
    assert "workspace-page:open" in default


def test_default_allowed_commands_include_the_audio_commands():
    # ACC-AGENT-137: every command the audio extension registers is allowed.
    default = json.loads(SCHEMA.read_text(encoding="utf-8"))["properties"][
        "allowedCommands"
    ]["default"]
    for command in ("audio:toggle", "audio:enable", "audio:disable", "audio:player"):
        assert command in default
    assert "audio:play-file" not in default
    assert "audio:stop-playback" not in default
