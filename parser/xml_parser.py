import xml.etree.ElementTree as ET
from utils.exceptions import FileParsingError
from utils.decorators import log_execution 

@log_execution    
def parse_xml(file_path):
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()

        users = []
        for user in root.findall('user'):
            users.append({
                "id": int(user.find('id').text),
                "name": user.find('name').text,
                "score": int(user.find('score').text)
            })
        return users
    except Exception as e:
        raise FileParsingError(f"XML parsing failed: {e}")
