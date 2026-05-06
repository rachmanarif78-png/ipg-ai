from typing import Type

from pydantic import BaseModel, Field

from crewai.tools import BaseTool

#from src.flow_project_ai_mobeng.tools.tools_anomali import Toolsanomali


class Tool_helmet_detection_input(BaseModel):
    """Input schema for MyCustomTool."""

    argument: str = Field(..., description="location file")


class Tool_helmet_detection_input(BaseTool):
    name: str = "Tool helmet detection"
    description: str = "tool deteksi yang tidak pakai helm"
    args_schema: Type[BaseModel] = Tool_helmet_detection_input

    def _run(self, argument: str) -> str:
        # Implementation goes here
        return "this is an example of a tool output, ignore it and move along."
