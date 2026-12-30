"""Adapter contract tests; run separately: python tests/test_emby_adapter_offline.py.

No Home Assistant installation, real Emby server or credentials necessary.
The HTTP transport is mocked; these are not live/server compatibility tests.
"""
import importlib
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import AsyncMock, MagicMock

# Isolate the REST adapter from Home Assistant's integration entry point.
package = types.ModuleType("_emby_adapter_test")
package.__path__ = [str(Path(__file__).resolve().parents[1] / "custom_components" / "embyha")]
sys.modules[package.__name__] = package
api = importlib.import_module("_emby_adapter_test.api")
security = importlib.import_module("_emby_adapter_test.security")
ws = importlib.import_module("_emby_adapter_test.ws_client")


class AdapterTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.session = MagicMock()
        self.client = api.EmbyApiClient("https://media.example.test/proxy", self.session, "fake-token")

    def test_api_root(self):
        self.assertEqual(self.client.server_url, "https://media.example.test/proxy/emby")
        self.assertEqual(api.emby_api_root("http://server:8096/emby/"), "http://server:8096/emby")
        self.assertEqual(api.emby_web_root(self.client.server_url), "https://media.example.test/proxy")
        self.assertEqual(self.client.get_emby_url("12345"), "https://media.example.test/proxy/web/index.html#!/item?id=12345")

    def test_auth_headers(self):
        self.assertEqual(self.client._headers["X-Emby-Token"], "fake-token")
        self.assertTrue(self.client._headers["X-Emby-Authorization"].startswith("Emby "))
        self.assertNotIn("X-MediaBrowser-Token", self.client._headers)

    async def test_server_identity(self):
        self.client._request = AsyncMock(return_value={"Version": "4.9.0.0", "Id": "server"})
        self.assertEqual((await self.client.validate_connection())["Id"], "server")
        self.client._request.return_value = {"ProductName": "Emby Server", "Version": "4.8.11.0"}
        await self.client.validate_connection()
        for bad in [{"ProductName": "Jellyfin Server", "Version": "10.11.0"},
                    {"Version": "10.11.0"}, {"ServerName": "Emby"}, [], None]:
            self.client._request.return_value = bad
            with self.assertRaises(api.EmbyConnectionError):
                await self.client.validate_connection()

    async def test_user_route(self):
        self.client._request = AsyncMock(return_value={"Items": [{"Id": "123"}]})
        self.assertEqual(await self.client.get_users(), [{"Id": "123"}])
        self.client._request.assert_awaited_with("GET", "/Users/Query")
        self.assertEqual(await self.client.get_libraries("user"), [{"Id": "123"}])
        self.client._request.assert_awaited_with("GET", "/Users/user/Views")
        await self.client.get_item("user", "123")
        self.assertEqual(self.client._request.call_args.args[1], "/Users/user/Items/123")

    async def test_favorite_and_played(self):
        self.client._request = AsyncMock(return_value=None)
        for enabled, method in [(True, "POST"), (False, "DELETE")]:
            self.assertTrue(await self.client.update_favorite("user", "123", enabled))
            self.assertEqual(self.client._request.call_args.args, (method, "/Users/user/FavoriteItems/123"))
            self.assertTrue(await self.client.update_played_status("user", "123", enabled))
            self.assertEqual(self.client._request.call_args.args, (method, "/Users/user/PlayedItems/123"))

    async def test_remote_control(self):
        self.client._request = AsyncMock(return_value=None)
        self.assertTrue(await self.client.session_general_command("session", "SetVolume", {"Volume": "30"}))
        self.assertEqual(self.client._request.call_args.args, ("POST", "/Sessions/session/Command/SetVolume"))
        self.assertTrue(await self.client.session_control("session", "TogglePause"))
        self.assertEqual(self.client._request.call_args.args, ("POST", "/Sessions/session/Playing/PlayPause"))

    async def test_actual_request_path_and_field_translation(self):
        response = MagicMock(status=200, headers={}, content_type="application/json")
        response.json = AsyncMock(return_value={"Id": "123"})
        self.session.request.return_value.__aenter__.return_value = response
        result = await self.client._request("GET", "/Items/123", params={"UserId": "user", "Fields": "UserData,Overview,RunTimeTicks,MediaStreams"})
        self.assertEqual(result["Id"], "123")
        call = self.session.request.call_args
        self.assertEqual(call.args[1], "https://media.example.test/proxy/emby/Users/user/Items/123")
        self.assertEqual(call.kwargs["params"], {"Fields": "Overview,MediaStreams", "EnableUserData": "true"})

    async def test_empty_command_response(self):
        response = MagicMock(status=200, headers={}, content_type="text/plain")
        response.read = AsyncMock(return_value=b"")
        self.session.request.return_value.__aenter__.return_value = response
        self.assertTrue(await self.client.session_control("session", "Pause"))

    async def test_storage_unknown(self):
        self.assertIsNone(await self.client.get_storage_info())

    def test_numeric_ids_and_traversal(self):
        for good in ["1", "123456789", "00123", "11d6bf041f2b4cfbbae8d4f17fa2ab2e"]:
            self.assertTrue(security.is_valid_item_id(good))
        self.assertEqual(security.validate_item_id("00123"), "00123")
        for bad in ["../123", "123/456", "123?q=1", "%2e%2e", "1"*21, "abc", "123#foo"]:
            self.assertFalse(security.is_valid_item_id(bad))

    def test_native_intro_and_credits(self):
        chapters = [
            {"MarkerType": "IntroStart", "StartPositionTicks": 10},
            {"MarkerType": "Chapter", "StartPositionTicks": 20},
            {"MarkerType": "IntroEnd", "StartPositionTicks": 50},
            {"MarkerType": "CreditsStart", "StartPositionTicks": 100},
        ]
        self.assertEqual(api.segments_from_chapters(chapters, 130), [
            {"Type": "Intro", "StartTicks": 10, "EndTicks": 50},
            {"Type": "Outro", "StartTicks": 100, "EndTicks": 130},
        ])
        self.assertEqual(api.segments_from_chapters(chapters[:1], 130), [])

    async def test_websocket_sessions_message(self):
        receiver = ws.EmbyWebSocketClient(self.session, "http://server:8096", "fake-token", "embyha")
        callback = MagicMock()
        receiver.set_on_session_update(callback)
        await receiver._handle_message('{"MessageType":"Sessions","Data":[{"Id":"session"}]}')
        callback.assert_called_once_with([{"Id": "session"}])
        self.assertNotIn("fake-token", receiver._redact_secret("ws://server?api_key=fake-token"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
