class MCPClient:
    def __init__(self, server_url):
        self.server_url = server_url

    def send_request(self, payload):
        print(f"Sending to MCP: {payload}")
        return {"status": "success", "result": None}
