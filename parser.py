import xml.etree.ElementTree as ET

def parse_xtce(file):
    tree = ET.parse(file)
    root = tree.getroot()

    data = {
        "parameters": []
    }

    
    for param in root.findall(".//Parameter"):
        name = param.get("name")
        if name:
            data["parameters"].append(name)

    return data


if __name__ == "__main__":
    result = parse_xtce("sample.xml")
    print("Parsed Data:", result)




