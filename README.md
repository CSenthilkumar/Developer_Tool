# XML ↔ JSON Converter Web App (Python + Flask)

## Features
- Convert XML to JSON via `/xml-to-json` POST endpoint
- Convert JSON to XML via `/json-to-xml` POST endpoint

## How to run
```bash
pip install -r requirements.txt
python app.py
```

## Example usage

### XML to JSON
```bash
curl -X POST -H "Content-Type: application/xml" --data '<note><to>User</to></note>' http://localhost:5000/xml-to-json
```

### JSON to XML
```bash
curl -X POST -H "Content-Type: application/json" --data '{"note":{"to":"User"}}' http://localhost:5000/json-to-xml
```
