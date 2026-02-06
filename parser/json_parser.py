import json
from utils.exceptions import FileParsingError
from utils.decorators import log_execution

@log_execution  
def parse_json(file_path):
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
            return data["users"]
    except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
        raise FileParsingError(f"JSON parsing failed: {e}")
