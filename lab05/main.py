from logstats import count_levels, top_errors, format_report

def main():
    filename = "events.log"
    
    with open(filename, encoding="utf-8") as log_file:
        counts = count_levels(log_file)
    
    with open(filename, encoding="utf-8") as log_file:
        errors = top_errors(log_file, 3)
    
    total_lines = sum(counts.values())
    error_count = counts.get("ERROR", 0)
    broken_count = counts.get("BROKEN", 0)
    
    print(total_lines)
    print(error_count)
    print(broken_count)
