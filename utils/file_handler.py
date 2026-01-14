def read_sales_file(file_path):
    try:
        # Try UTF-8 first, fallback to latin-1, cp1252
        for encoding in ("utf-8", "latin-1", "cp1252"):
            try:
                with open(file_path, "r", encoding=encoding, errors="replace") as f:
                    lines = f.readlines()
                break
            except UnicodeDecodeError:
                continue

        # Remove header row + empty lines
        cleaned_lines = [line.strip() for line in lines if line.strip()]
        if cleaned_lines[0].startswith("TransactionID"):
            cleaned_lines = cleaned_lines[1:]

        return cleaned_lines

    except FileNotFoundError:
        print("Error: File not found.")
        return []

