from sqlalchemy.orm import Session
from .registry import TOOLS


def run_tool(db: Session, tool_name: str, **kwargs):

    if tool_name not in TOOLS:
        return {"error": f"Tool '{tool_name}' not found"}

    tool_function = TOOLS[tool_name]

    try:
        result = tool_function(db, **kwargs)
        return {"success": True, "data": result}
    except Exception as e:
        return {"error": str(e)}
