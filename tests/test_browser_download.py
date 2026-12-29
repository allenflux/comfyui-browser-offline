"""Exercise the Browser node without starting ComfyUI or contacting an external host."""
import io
import os
import sys
import tempfile
import unittest
from importlib import import_module
from pathlib import Path
from types import ModuleType
from unittest.mock import patch

import requests
import torch
from PIL import Image


class BrowserDownloadTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        package = ModuleType("_browser_download_test")
        package.__path__ = [str(Path(__file__).resolve().parents[1])]
        cls.folders = ModuleType("folder_paths")
        modules = patch.dict(sys.modules, {package.__name__: package, "folder_paths": cls.folders})
        modules.start()
        cls.addClassCleanup(modules.stop)
        cls.node = import_module(package.__name__ + ".nodes.load_image_by_url")
        cls.guard = import_module(package.__name__ + "._media_guard")

    @patch("requests.Session.send", autospec=True)
    @patch("socket.getaddrinfo", return_value=[(2, 1, 6, "", ("93.184.216.34", 8443))])
    def test_public_download_and_cache(self, dns, send):
        pixels = io.BytesIO()
        Image.new("RGB", (3, 2), "red").save(pixels, format="PNG")
        response = requests.Response()
        response.status_code = 200
        response._content, response._content_consumed = pixels.getvalue(), True
        send.return_value = response
        url = "https://cdn.example.org:8443/photo.png?version=1"
        with tempfile.TemporaryDirectory() as root, patch.dict(os.environ, {}, clear=True):
            self.folders.get_input_directory = lambda: root
            node = self.node.LoadImageByUrl()
            image, = node.run(url)
            cached, = node.run(url)
            self.assertEqual(tuple(image.shape), (1, 2, 3, 3))
            self.assertTrue(torch.equal(image, cached))
        dns.assert_called_once()
        send.assert_called_once()
        session, request = send.call_args.args
        self.assertFalse(session.trust_env)
        self.assertIsInstance(session.get_adapter(url), self.guard.PublicHTTPSAdapter)
        self.assertEqual(request.url, url)
        self.assertFalse(send.call_args.kwargs["allow_redirects"])
        self.assertEqual(send.call_args.kwargs["timeout"], 30)

    @patch("requests.Session.send")
    @patch("socket.getaddrinfo", return_value=[(2, 1, 6, "", ("10.0.0.4", 443))])
    def test_reject_before_download(self, dns, send):
        for url in ("https://internal.example.org/x", "http://cdn.example.org/x", "https://user@cdn.example.org/x"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                self.node._download_image(url)
        send.assert_not_called()

    @patch("socket.getaddrinfo", return_value=[(2, 1, 6, "", ("93.184.216.34", 443))])
    @patch("requests.Session.get")
    def test_redirect_and_stream_limit(self, get, dns):
        response = get.return_value.__enter__.return_value
        response.status_code = 302
        with self.assertRaisesRegex(ValueError, "302"):
            self.node._download_image("https://cdn.example.org/x")
        response.status_code = 200
        response.iter_content.return_value = [range(32 * 1024 * 1024 + 1)]
        with self.assertRaisesRegex(ValueError, "32 MiB"):
            self.node._download_image("https://cdn.example.org/x")


if __name__ == "__main__":
    unittest.main()
