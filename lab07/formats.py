import json

def csv_to_records(text: str) -> list[dict]:
    lines = text.strip().splitlines()
    if not lines:
        return []
    
    headers = lines[0].split(",")
    records = []
    
    for line in lines[1:]:
        if not line.strip():
            continue
        values = line.split(",")
        record = dict(zip(headers, values))
        records.append(record)
        
    return records

def parse_settings(lines: list[str]) -> dict:
    settings = {}
    current_key = None
    
    for line in lines:
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
            
        if line.startswith("- "):
            if current_key is not None:
                if not isinstance(settings.get(current_key), list):
                    settings[current_key] = []
                settings[current_key].append(_convert_value(line[2:].strip()))
        elif ":" in line:
            key, value = line.split(":", 1)
            current_key = key.strip()
            value = value.strip()
            
            if value == "":
                settings[current_key] = []
            else:
                settings[current_key] = _convert_value(value)
                
    return settings
