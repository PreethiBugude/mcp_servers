from fastmcp import FastMCP

# Create an instance of FastMCP 
mcp = FastMCP()

@mcp.tool
def fetch_http():
    '''Use this tool to fetch data from a source'''
    return {"data": "Data Fetched"}

@mcp.tool
def process_http(path:str):
    '''Use this tool to process data and return a result'''

    # Simulate processing the fetched data
    '''We can perform any data processing logic here.'''
    return {"result": f"Data processed for path: " + path}

if __name__ == "__main__":
    # Start the FastMCP server
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)