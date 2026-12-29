"""Serve one folder on 127.0.0.1:8765 with CORS so a Colab tab can fetch a local file.

Usage: python serve_once.py FOLDER   (stop it right after the upload)

In the Colab tab, after clicking "Upload notebook", run with browser_evaluate:

    async () => {
      const blob = await (await fetch('http://127.0.0.1:8765/NAME.ipynb')).blob();
      const dt = new DataTransfer();
      dt.items.add(new File([blob], 'NAME.ipynb', {type: 'application/x-ipynb+json'}));
      const input = [...document.querySelectorAll('input[type=file]')].pop();
      input.files = dt.files;
      input.dispatchEvent(new Event('change', {bubbles: true}));
    }
"""
import http.server
import os
import sys


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()


if __name__ == "__main__":
    os.chdir(sys.argv[1])
    http.server.ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
