import os
import logging

logger = logging.getLogger("ToolGenerator")

class ToolGenerator:
    """
    Generates Python tool files in the tools directory.
    """
    def __init__(self, tools_path: str):
        self.tools_path = tools_path
        if not os.path.exists(self.tools_path):
            os.makedirs(self.tools_path)

    def generate(self, name: str, logic_code: str):
        """
        Wraps logic_code into a standard function and writes to a file.
        """
        file_path = os.path.join(self.tools_path, f"{name}.py")
        
        # Non-f-string template to avoid early interpolation issues
        template = """
import logging

logger = logging.getLogger("tools.{{name}}")

def execute(*args, **kwargs):
    \"\"\"
    Auto-generated tool: {{name}}
    \"\"\"
    try:
        logger.info("Executing tool: {{name}}")
        # --- START LOGIC ---
{{logic_code}}
        # --- END LOGIC ---
    except Exception as e:
        logger.error(f"Error in tool {{name}}: {e}")
        raise e
"""
        # Indent logic_code correctly
        indented_logic = "\n".join(["        " + line for line in logic_code.split("\n")])
        
        content = template.replace("{{name}}", name).replace("{{logic_code}}", indented_logic)

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")
        
        logger.info(f"Tool file generated: {file_path}")
        return file_path
