import xml.etree.ElementTree as ET

def parse_xtce(file):
    tree = ET.parse(file)
    root = tree.getroot()

    print("Root:", root.tag)

    for param in root.findall(".//Parameter"):
        name = param.get("name")
        print("Parameter:", name)

if __name__ == "__main__":
    parse_xtce("sample.xml")