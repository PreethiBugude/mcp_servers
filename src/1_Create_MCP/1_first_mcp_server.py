from fastmcp import FastMCP

# Create an instance of FastMCP 
mcp = FastMCP()

@mcp.tool
def fetchData():
    '''Use this tool to fetch data from a source'''
    return {"data": "Data Fetched"}

@mcp.tool
def process(path:str):
    '''Use this tool to process data and return a result'''

    # Simulate processing the fetched data
    '''We can perform any data processing logic here.'''
    return {"result": f"Data processed for path: " + path}

if __name__ == "__main__":
    # Start the FastMCP server
    mcp.run(transport="stdio")