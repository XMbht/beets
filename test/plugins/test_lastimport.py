"""Tests for the lastimport plugin."""

from unittest.mock import Mock, patch

from beets import config
from beets.test.helper import PluginTestCase
from beetsplug.lastimport import import_lastfm


class LastImportRetryTest(PluginTestCase):
    plugin = "lastimport"

    def test_logs_failure_after_final_retry(self):
        config["lastfm"]["user"] = "alice"
        config["lastimport"]["retry_limit"] = 2
        log = Mock()

        with patch("beetsplug.lastimport.fetch_tracks", return_value=([], 1)):
            import_lastfm(self.lib, log)

        log.info.assert_any_call(
            "Retrying page #{}... ({}/{} retry)", 1, 1, 2
        )
        assert not any(
            call.args == ("Retrying page #{}... ({}/{} retry)", 1, 2, 2)
            for call in log.info.call_args_list
        )
        log.error.assert_any_call(
            "FAIL: unable to fetch page #{}, tried {} times", 1, 2
        )
