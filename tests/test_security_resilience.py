"""Offline regression tests for technical safeguards; no broker or external calls."""

import logging
from pathlib import Path
from unittest.mock import MagicMock

import pandas as pd
import pytest
import requests
from click.testing import CliRunner

from autotrader import autoplot, utilities
from autotrader.bin import cli
from autotrader.comms import tg
from data import cache


def test_clone_uses_argv_and_propagates_failure(monkeypatch, tmp_path):
    target = tmp_path / "demo folder"
    run = MagicMock(side_effect=cli.subprocess.CalledProcessError(1, ["git"]))
    monkeypatch.setattr(cli.subprocess, "run", run)
    result = CliRunner().invoke(cli.init, ["--demo", str(target)])
    assert result.exit_code == 1
    assert "clone failed" in result.output
    assert run.call_args.args[0] == [
        "git",
        "clone",
        "--",
        "https://github.com/kieran-mackle/autotrader-demo",
        str(target),
    ]
    assert run.call_args.kwargs == {"check": True}


def test_init_preserves_existing_credentials(tmp_path):
    config = tmp_path / "config"
    config.mkdir()
    target = config / "keys.yaml"
    target.write_text("# existing local configuration\n")
    result = CliRunner().invoke(cli.init, [str(tmp_path)])
    assert result.exit_code == 0
    assert target.read_text() == "# existing local configuration\n"


def test_demo_requires_reviewed_local_path(monkeypatch, tmp_path):
    run = MagicMock()
    monkeypatch.setattr(cli.subprocess, "run", run)
    assert CliRunner().invoke(cli.demo, []).exit_code != 0
    run.assert_not_called()
    script = tmp_path / "demo.py"
    script.touch()
    assert CliRunner().invoke(cli.demo, ["--script", str(script)]).exit_code == 0
    assert run.call_args.args[0][-1] == str(script.resolve())


def test_failed_download_preserves_destination(monkeypatch, tmp_path):
    target = tmp_path / "template.py"
    target.write_bytes(b"existing content")
    response = MagicMock()
    response.__enter__.return_value = response

    def chunks(**kwargs):
        yield b"partial file"
        raise requests.ConnectionError("interrupted")

    response.iter_content.side_effect = chunks
    get = MagicMock(return_value=response)
    monkeypatch.setattr(cli.requests, "get", get)
    with pytest.raises(requests.ConnectionError):
        cli.download_file("https://example.invalid/template.py", tmp_path)
    assert get.call_args.kwargs["timeout"] == (5, 30)
    assert target.read_bytes() == b"existing content"
    assert list(tmp_path.iterdir()) == [target]


def test_telegram_timeout_does_not_log_credentials(monkeypatch, caplog):
    token = "test-marker-not-a-credential"
    post = MagicMock(side_effect=requests.Timeout(token))
    monkeypatch.setattr(tg.requests, "post", post)
    bot = tg.Telegram(token, chat_id="test-chat", logger_kwargs={"stdout": False})
    with caplog.at_level(logging.ERROR):
        bot.send_message("test & message")
    assert post.call_args.kwargs["timeout"] == (5, 15)
    assert post.call_args.kwargs["data"]["text"] == "test & message"
    assert token not in caplog.text
    assert "delivery failed" in caplog.text


def test_telegram_lookup_timeout_is_handled(monkeypatch):
    get = MagicMock(side_effect=requests.Timeout("test-marker"))
    monkeypatch.setattr(tg.requests, "get", get)
    bot = tg.Telegram("test-marker", logger_kwargs={"stdout": False})
    assert bot.chat_id is None
    assert get.call_args.kwargs["timeout"] == (5, 15)


def test_monitor_bind_conflict_fails_closed(monkeypatch):
    # No actual listeners, subprocesses or external process inspection.
    monkeypatch.setattr(utilities, "Gauge", MagicMock())
    start = MagicMock(side_effect=OSError("port busy"))
    monkeypatch.setattr(utilities.Monitor, "start_server", start)
    m = utilities.Monitor(
        port=8009,
        environment="paper",
        initial_nav=None,
        max_nav=None,
        sleep_time=30,
        broker="virtual",
    )
    with pytest.raises(OSError, match="port busy"):
        m._initialise()
    start.assert_called_once_with(8009)


def test_monitor_defaults_to_loopback(monkeypatch):
    start = MagicMock()
    monkeypatch.setattr(utilities, "start_http_server", start)
    utilities.Monitor.start_server(8009)
    start.assert_called_once_with(8009, addr="127.0.0.1")


def test_logger_reinitialisation_closes_old_file(tmp_path):
    name = "test-security-resilience"
    logger = utilities.get_logger(name, stdout=False, file=True, log_dir=str(tmp_path))
    previous = logger.handlers[0]
    try:
        utilities.get_logger(name, stdout=False, file=True, log_dir=str(tmp_path))
        assert previous.stream is None
        assert len(logger.handlers) == 1
    finally:
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)
            handler.close()


def test_cache_atomic_write_failure_keeps_previous_file(monkeypatch, tmp_path):
    observed = Path(__file__).resolve().parents[1] / "data/cache/FCE1_1m.csv"
    real = pd.read_csv(observed, index_col=0, parse_dates=True, nrows=10)
    bars = (
        real.rename(
            columns={"Open": "o", "High": "h", "Low": "l", "Close": "c", "Volume": "v"}
        )
        .assign(t=real.index.map(lambda x: x.timestamp()))
        .to_dict("records")
    )
    monkeypatch.setattr(cache, "CACHE_DIR", tmp_path)
    cache.ingest("FCE1!", "1m", bars)
    target = cache.cache_path("FCE1!", "1m")
    prior = target.read_bytes()

    def fail(*args, **kwargs):
        raise OSError("simulated disk failure")

    monkeypatch.setattr(cache.os, "replace", fail)
    with pytest.raises(OSError, match="disk failure"):
        cache.ingest("FCE1!", "1m", bars)
    assert target.read_bytes() == prior
    assert list(tmp_path.iterdir()) == [target]


@pytest.mark.parametrize("interval", ["../unsafe", "1m/other", ""])
def test_cache_rejects_invalid_interval(interval):
    with pytest.raises(ValueError, match="Unsupported"):
        cache.cache_path("FCE1!", interval)


def test_bokeh_chart_works_on_observed_bars(monkeypatch, tmp_path):
    source = Path(__file__).resolve().parents[1] / "data/cache/FCE1_1m.csv"
    frame = pd.read_csv(source, index_col=0, parse_dates=True, nrows=20)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(autoplot, "show", MagicMock())
    autoplot.AutoPlot(frame).plot(instrument="FCE1!", show_fig=True)
    autoplot.show.assert_called_once()
