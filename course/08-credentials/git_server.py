"""A tiny Git-over-HTTP server for practice. Needs Python 3 and Git. Local use only.

Usage:   python3 git_server.py FOLDER [PORT]
         FOLDER holds Git repositories, for example FOLDER/learn-jenkins
Private: set GIT_USER and GIT_PASS first. Then every request needs that login,
         just like a private repository on a hosting site.
URL:     http://localhost:8000/learn-jenkins
"""
import base64
import os
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

ROOT = os.path.abspath(sys.argv[1])
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8000
USER, PASSWORD = os.environ.get("GIT_USER"), os.environ.get("GIT_PASS")


class Handler(BaseHTTPRequestHandler):
    def handle_git(self):
        if USER:
            want = "Basic " + base64.b64encode(f"{USER}:{PASSWORD}".encode()).decode()
            if self.headers.get("Authorization") != want:
                self.send_response(401)
                self.send_header("WWW-Authenticate", 'Basic realm="git"')
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
        path, _, query = self.path.partition("?")
        env = dict(os.environ, GIT_PROJECT_ROOT=ROOT, GIT_HTTP_EXPORT_ALL="1",
                   PATH_INFO=path, QUERY_STRING=query, REQUEST_METHOD=self.command,
                   CONTENT_TYPE=self.headers.get("Content-Type", ""),
                   HTTP_CONTENT_ENCODING=self.headers.get("Content-Encoding", ""))
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        done = subprocess.run(["git", "http-backend"], input=body, env=env, capture_output=True)
        head, _, out = done.stdout.partition(b"\r\n\r\n")
        status, headers = 200, []
        for line in head.decode().split("\r\n"):
            key, _, value = line.partition(": ")
            if key.lower() == "status":
                status = int(value.split()[0])
            elif key:
                headers.append((key, value))
        self.send_response(status)
        for key, value in headers:
            self.send_header(key, value)
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    do_GET = do_POST = handle_git


if __name__ == "__main__":
    print("serving", ROOT, "on http://localhost:%d (private: %s)" % (PORT, bool(USER)), flush=True)
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
