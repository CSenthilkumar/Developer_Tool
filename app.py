from flask import Flask, request, render_template
import xmltodict
import json
import yaml
from xml.dom import minidom
import xml.etree.ElementTree as ET
import re
import language_tool_python

app = Flask(__name__)

# -----------------------
# UI Route
# -----------------------
@app.route("/")
def home():
    return render_template("index.html")

# -----------------------
# XML to JSON
# -----------------------
@app.route("/xml-to-json", methods=["POST"])
def xml_to_json():
    try:
        xml_data = request.data.decode("utf-8")
        json_data = json.dumps(xmltodict.parse(xml_data), indent=4)
        return json_data
    except Exception as e:
        return str(e), 400

# -----------------------
# JSON to XML
# -----------------------
@app.route("/json-to-xml", methods=["POST"])
def json_to_xml():
    try:
        json_obj = request.get_json(force=True)  # Force parse JSON body
        xml_data = xmltodict.unparse(json_obj, pretty=True)
        return xml_data
    except Exception as e:
        return str(e), 400

# -----------------------
# Properties to YAML
# -----------------------
@app.route("/properties-to-yaml", methods=["POST"])
def properties_to_yaml():
    try:
        properties_str = request.data.decode("utf-8")
        props = {}
        for line in properties_str.splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                key, value = line.split("=", 1)
                props[key.strip()] = value.strip()
        yaml_data = yaml.dump(props, default_flow_style=False, sort_keys=False)
        return yaml_data
    except Exception as e:
        return str(e), 400

# -----------------------
# XML Formatter
# -----------------------
@app.post("/xml-formatter")
def xml_formatter():
    try:
        xml_str = request.data.decode("utf-8").strip()
        parser = ET.XMLParser(target=ET.TreeBuilder())
        root = ET.fromstring(xml_str, parser=parser)
        xml_clean = ET.tostring(root, encoding="unicode")
        dom = minidom.parseString(xml_clean)
        pretty_xml = dom.toprettyxml(indent="    ")
        pretty_xml = "\n".join([line for line in pretty_xml.split("\n") if line.strip()])
        return pretty_xml
    except Exception as e:
        return f"Error formatting XML: {e}", 400

# -----------------------
# XML Minifier
# -----------------------
@app.post("/xml-minifier")
def xml_minifier():
    try:
        xml_str = request.data.decode("utf-8")
        minified = re.sub(r">\s+<", "><", xml_str.strip())
        return minified
    except Exception as e:
        return f"Error minifying XML: {e}", 400

# -----------------------
# JSON Formatter
# -----------------------
@app.route("/json-formatter", methods=["POST"])
def json_formatter():
    try:
        json_obj = json.loads(request.data.decode("utf-8"))
        pretty_json = json.dumps(json_obj, indent=4)
        return pretty_json
    except Exception as e:
        return str(e), 400

# -----------------------
# JSON Minifier
# -----------------------
@app.route("/json-minifier", methods=["POST"])
def json_minifier():
    try:
        json_obj = json.loads(request.data.decode("utf-8"))
        minified_json = json.dumps(json_obj, separators=(",", ":"))
        return minified_json
    except Exception as e:
        return str(e), 400

# -----------------------
# Helper: Flatten nested dicts/lists into key-value lines
# -----------------------
def flatten_dict(d, parent_key="", sep="."):
    items = []
    if isinstance(d, dict):
        for k, v in d.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            items.extend(flatten_dict(v, new_key, sep=sep))
    elif isinstance(d, list):
        for i, v in enumerate(d, 1):
            new_key = f"{parent_key}[{i}]"
            items.extend(flatten_dict(v, new_key, sep=sep))
    else:
        items.append(f"{parent_key}: {d}")
    return items

# -----------------------
# XML to Text
# -----------------------
@app.route("/xml-to-text", methods=["POST"])
def xml_to_text():
    try:
        xml_str = request.data.decode("utf-8")
        parsed_dict = xmltodict.parse(xml_str)
        lines = flatten_dict(parsed_dict)
        return "\n".join(lines)
    except Exception as e:
        return str(e), 400

# -----------------------
# JSON to Text
# -----------------------
@app.route("/json-to-text", methods=["POST"])
def json_to_text():
    try:
        json_obj = json.loads(request.data.decode("utf-8"))
        lines = flatten_dict(json_obj)
        return "\n".join(lines)
    except Exception as e:
        return str(e), 400

# -----------------------
# Grammar Fix
# -----------------------
@app.route("/grammar-fix", methods=["POST"])
def grammar_fix():
    try:
        text = request.data.decode("utf-8")
        tool = language_tool_python.LanguageTool('en-US')
        matches = tool.check(text)
        corrected = language_tool_python.utils.correct(text, matches)
        return corrected
    except Exception as e:
        return str(e), 400


if __name__ == "__main__":
    app.run(debug=True)
