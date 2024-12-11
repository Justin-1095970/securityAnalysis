import json
import jsonschema

def parse_json(file):
    try:
        with open(file) as f:
            data = json.load(f)
            return data
    except json.decoder.JSONDecodeError as e:
        raise ValueError(f"Error loading json file: {e}")



