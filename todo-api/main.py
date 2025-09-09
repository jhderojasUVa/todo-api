import http.server
import json
import socketserver
import os
import uuid

# Set up the file path for the TODOs
# Get the directory where the script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TODO_FILE = os.path.join(BASE_DIR, "todos.json")

# A simple class to handle requests
class TodoHandler(http.server.BaseHTTPRequestHandler):
    # This is an internal method and that's why we use _ before
    def _send_response(self, status, content, content_type="application/json"):
        """
        Check the status is valid by the dictionary python provides
        """
        if status not in self.responses:
            # Fallback to a 500 error
            self.send_response(500)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"success": False, "error": "invalid status code"}).encode("utf-8"))
            return
        
        self.send_response(status)
        self.send_header("Content-type", content_type)
        self.end_headers()
        self.wfile.write(json.dumps(content).encode("utf-8"))

    def _read_todos(self):
        if not os.path.exists(TODO_FILE):
            print("File not found, responsed plain")
            return {
                "sucess": True,
                "data": []
            }
        with open(TODO_FILE, "r") as f:
            print("File found")
            return {
                "success": True,
                "data": json.load(f)
            }

    def _write_todos(self, todos):
        with open(TODO_FILE, "w") as f:
            json.dump(todos, f, indent=2)

    def do_GET(self):
        """Handle GET requests to retrieve todos."""
        if self.path == "/todos":
            todos = self._read_todos()
            self._send_response(200, {"success": True, "data": todos})
        else:
            self._send_response(404, {"success": False, "error": "Not Found"})

    def do_POST(self):
        """Handle POST requests to add a new todo."""
        if self.path == "/todos":
            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length)
            try:
                new_todo = json.loads(post_data)
                
                # Check for required fields
                if "task" not in new_todo:
                    self._send_response(400, {"success": False, "error": "Task field is required."})
                    return
                
                todos = self._read_todos()
                
                # Assign a new ID
                new_todo["id"] = str(uuid.uuid4())
                new_todo["completed"] = new_todo.get("completed", False)
                
                todos.append(new_todo)
                self._write_todos(todos)
                
                self._send_response(201, new_todo)
            except json.JSONDecodeError:
                self._send_response(400, {"success": False, "error": "Invalid JSON format."})
        else:
            self._send_response(404, {"success": False,  "error": "Not Found"})

    def do_PUT(self):
        """Handle PUT requests to update an existing todo."""
        # The path should be like /todos/<id>
        if self.path.startswith("/todos/"):
            try:
                todo_id = self.path.split("/")[-1]
                content_length = int(self.headers["Content-Length"])
                put_data = self.rfile.read(content_length)
                update_data = json.loads(put_data)
                
                todos = self._read_todos()
                found = False
                for i, todo in enumerate(todos):
                    if todo["id"] == todo_id:
                        todos[i].update(update_data)
                        self._write_todos(todos)
                        self._send_response(200, todos[i])
                        found = True
                        break
                
                if not found:
                    self._send_response(404, {"success": False, "error": "TODO not found."})
            except (ValueError, IndexError):
                self._send_response(400, {"success": False, "error": "Invalid ID in URL."})
            except json.JSONDecodeError:
                self._send_response(400, {"success": False, "error": "Invalid JSON format."})
        else:
            self._send_response(404, {"success": False, "error": "Not Found."})
    
    def do_DELETE(self):
        """Handle DELETE requests to remove a todo."""
        if self.path.startswith("/todos/"):
            try:
                todo_id = self.path.split("/")[-1]
                todos = self._read_todos()
                original_length = len(todos)
                todos = [todo for todo in todos if todo["id"] != todo_id]
                
                if len(todos) < original_length:
                    self._write_todos(todos)
                    self._send_response(200, {"success": True, "data": f"TODO {todo_id} deleted successfully."})
                else:
                    self._send_response(404, {"success": False, "error": "TODO not found."})
            except (ValueError, IndexError):
                self._send_response(400, {"success": False, "error": "Invalid ID in URL."})
        else:
            self._send_response(404, {"success": False, "error": "Not Found"})

# Run the server
if __name__ == "__main__":
    PORT = 8000
    with socketserver.TCPServer(("", PORT), TodoHandler) as httpd:
        print(f"Serving on port {PORT}")
        print("Endpoints:")
        print("  GET /todos")
        print("  POST /todos")
        print("  PUT /todos/<id>")
        print("  DELETE /todos/<id>")
        httpd.serve_forever()