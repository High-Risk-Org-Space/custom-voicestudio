"""The OSS identity and active default ports have one editable manifest."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).parents[1]


def test_python_runtime_reads_the_central_app_config() -> None:
    from core import app_config

    config = json.loads((ROOT / "config/app.json").read_text(encoding="utf-8"))
    assert app_config.PRODUCT_NAME == config["productName"]
    assert app_config.APP_ID == config["appId"]
    assert (
        app_config.DEFAULT_BACKEND_PORT,
        app_config.DEFAULT_WEB_PORT,
        app_config.DEFAULT_ELECTRON_DEV_PORT,
    ) == (
        config["ports"]["backend"],
        config["ports"]["web"],
        config["ports"]["electronDev"],
    )


def test_python_rejects_invalid_electron_proxy_ports() -> None:
    from core.app_config import _validate_port_layout

    for ports in ((3900, 3901, 65535), (3900, 3903, 3902)):
        try:
            _validate_port_layout(*ports)
        except TypeError:
            continue
        raise AssertionError(f"accepted invalid port layout: {ports}")


def test_python_rejects_duplicate_ports() -> None:
    from core.app_config import _validate_port_layout

    for ports in ((3900, 3900, 3902), (3900, 3902, 3900), (3902, 3900, 3900)):
        try:
            _validate_port_layout(*ports)
        except TypeError:
            continue
        raise AssertionError(f"accepted duplicate port layout: {ports}")


def test_python_validates_required_ports_and_strings() -> None:
    from core.app_config import _required_port, _required_string

    assert _required_string("  VoiceStudio  ", "productName") == "VoiceStudio"
    for bad_string in ("", "   ", None, 42):
        try:
            _required_string(bad_string, "productName")
        except TypeError:
            continue
        raise AssertionError(f"accepted invalid manifest string: {bad_string!r}")

    assert _required_port(1, "backend") == 1
    assert _required_port(65535, "backend") == 65535
    for bad_port in (True, False, 0, -1, 65536, 3900.0, "3900", None):
        try:
            _required_port(bad_port, "backend")
        except TypeError:
            continue
        raise AssertionError(f"accepted invalid manifest port: {bad_port!r}")


def test_active_launchers_do_not_mirror_default_port_literals() -> None:
    active_files = (
        "electron/electron.vite.config.ts",
        "electron/vite.web.config.ts",
        "electron/src/main/backend.ts",
        "electron/src/main/dev-backend-proxy.ts",
        "electron/src/renderer/src/lib/api/client.ts",
        "electron/src/shared/api/client.ts",
        "scripts/dev-backend.mjs",
        "scripts/clear-dev-ports.mjs",
    )
    for relative in active_files:
        source = (ROOT / relative).read_text(encoding="utf-8")
        source = re.sub(r"/\*.*?\*/", "", source, flags=re.DOTALL)
        source = re.sub(r"//.*", "", source)
        for port in (3900, 3901, 3902, 3903):
            assert str(port) not in source, f"{relative} mirrors port {port}"
