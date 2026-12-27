# 🔐 API Key and Password Scanner

A simple Python tool that scans files for leaked API keys and passwords using basic pattern matching.

## Features

- Scans text files for common credential patterns
- Uses regex to find API keys, passwords, and other secrets
- Provides line numbers and context for findings
- Reports can be used to review and secure exposed credentials

## Installation

No external dependencies required! This tool uses only Python's standard library.

### Install Python (if not already installed)

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

**macOS:**
```bash
# Python is included, or install via brew:
brew install python
```

**Windows:**
Download from [python.org](https://www.python.org/downloads/)

## Usage

### Running the scanner

```bash
# From the project directory
python3 scanner.py

# Or make it executable and run directly
chmod +x scanner.py
./scanner.py
```

### Scanning a specific directory

```bash
# Scan the entire project
python3 scanner.py

# Scan a specific directory
python3 scanner.py
```

## What it scans

The tool looks for patterns like:

- API keys: `API_KEY:`, `private_key:`, etc.
- Passwords: `password:`, `pass:`, etc.
- Long alphanumeric strings (potential tokens)
- Common credential formats

### Supported file types:
- `.txt`
- `.py`
- `.js`
- `.html`
- `.json`
- `.md`
- `.env`

### Skipped file types:
- Binary files (images, executables, etc.)

## Example Output

```
🔐 API Key and Password Scanner
Scanning for commonly exposed credential patterns...

🔍 Scanning directory: /home/lengo/api-key-scanner

============================================================
  Scanning: test-files/config.txt
    🔓 Found 2 potential secrets:
      - Line 3: API Key declaration
        Text: 'API_KEY: my-super-secret-key-123456'...
  Scanning: test-files/script.py
    🔓 Found 3 potential secrets:
      - Line 6: API Key declaration
        Text: 'STRING'... (long alphanumeric string)
...
```

## Testing

Test files are included in the `test-files/` directory with fake examples of exposed credentials.

Run the scanner with these test files to see it in action:
```bash
python3 scanner.py
```

## Security Notes

⚠️ **Important:**
- This tool uses basic pattern matching and may produce false positives
- For production environments, consider using specialized security tools
- After scanning, immediately rotate any real credentials you find

## Customization

You can modify the patterns in `scanner.py` to add specific formats you want to detect:

```python
patterns = [
    # Add your custom patterns here
    (r'YOUR_PATTERN_HERE', 'Description of what this detects'),
]
```

## License

This is a learning tool for demonstration purposes only.

## Contributing

Feel free to modify and extend this tool for your own educational purposes.
