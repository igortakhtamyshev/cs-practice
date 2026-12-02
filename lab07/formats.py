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

def _convert_value(val: str):
    val_lower = val.lower()
    if val_lower in ("true", "yes"):
        return True
    if val_lower in ("false", "no"):
        return False
    
    try:
        if "." in val:
            return float(val)
        return int(val)
    except ValueError:
        return val

def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    result = []
    for row in rows:
        new_row = dict(row)
        if key in row and row[key] in extra:
            new_row.update(extra[row[key]])
        result.append(new_row)
    return result

def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)
