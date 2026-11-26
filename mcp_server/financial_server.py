from mcp.server.fastmcp import FastMCP
from ai_models.earnings_analysis import analyze_transcript

# Initialize MCP Server
mcp = FastMCP("Dhyanful Finance")

# Register an MCP tool
@mcp.tool()
def get_earnings_insights(company: str, transcript: str) -> dict:
    """Analyze an earnings transcript for growth and risk signals."""

    return analyze_transcript({
        "company": company,
        "transcript": transcript
    })


if __name__ == "__main__":
    mcp.run()
