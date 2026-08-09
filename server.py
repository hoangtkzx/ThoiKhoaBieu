import http.server
import socketserver
import webbrowser
import os
import sys

import json

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_POST(self):
        target_file = None
        if self.path in ['/api/schedule', '/schedule.json']:
            target_file = 'schedule.json'
        elif self.path in ['/api/todos', '/todos.json']:
            target_file = 'todos.json'

        if target_file:
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)
            
            try:
                data = json.loads(post_data.decode('utf-8'))
                json_path = os.path.join(DIRECTORY, target_file)
                with open(json_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                response = {"status": "ok", "message": f"Đã lưu vào {target_file} thành công!"}
                self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                response = {"status": "error", "message": str(e)}
                self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
        else:
            self.send_error(404, "Endpoint không tồn tại")

def run_server():
    os.chdir(DIRECTORY)
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        url = f"http://localhost:{PORT}/TKB.html"
        print("==================================================")
        print(f"  [TKB] May chu dang chay tai: {url}")
        print(f"  Thư muc: {DIRECTORY}")
        print("  Bấm Ctrl+C để dừng máy chủ.")
        print("==================================================")
        
        # Tự động mở trình duyệt
        try:
            webbrowser.open(url)
        except Exception as e:
            print(f"Không thể tự động mở trình duyệt: {e}")
            
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nĐã dừng máy chủ TKB.")
            sys.exit(0)

if __name__ == "__main__":
    run_server()
