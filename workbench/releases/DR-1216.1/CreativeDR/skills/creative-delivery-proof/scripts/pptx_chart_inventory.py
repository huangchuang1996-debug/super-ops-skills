"""Inventory classic editable charts, following actual Open XML slide references."""

import argparse
import json
import posixpath
from xml.etree import ElementTree as ET
from zipfile import ZipFile


REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PML = "http://schemas.openxmlformats.org/presentationml/2006/main"
DML = "http://schemas.openxmlformats.org/drawingml/2006/main"
CHART = "http://schemas.openxmlformats.org/drawingml/2006/chart"
NS = {"r": REL, "p": PML, "a": DML, "c": CHART}


def read_xml(package, part):
    return ET.fromstring(package.read(part))


def relationships(package, part):
    folder, name = posixpath.split(part)
    rel_path = posixpath.join(folder, "_rels", name + ".rels")
    if rel_path not in package.NameToInfo:
        return {}
    return {rel.attrib["Id"]: rel.attrib for rel in read_xml(package, rel_path)}


def destination(part, rel):
    target = rel["Target"]
    if target.startswith("/"):
        return target.lstrip("/")
    return posixpath.normpath(posixpath.join(posixpath.dirname(part), target))


def chart_data(package, part):
    chart = read_xml(package, part)
    plot = chart.find(".//c:plotArea", NS)
    series = [] if plot is None else [
        {
            "type": item.tag.rsplit("}", 1)[-1],
            "count": len(item.findall("c:ser", NS)),
        }
        for item in plot
        if item.tag.startswith(f"{{{CHART}}}") and item.tag.endswith("Chart")
    ]
    data = chart.find("c:externalData", NS)
    connection = relationships(package, part).get(data.get(f"{{{REL}}}id")) if data is not None else None
    source = "no_embedded_workbook_reference"
    if connection:
        if connection.get("TargetMode") == "External":
            source = "external_reference"
        else:
            target = destination(part, connection)
            if target in package.NameToInfo:
                source = "embedded_workbook_present" if target.lower().endswith(".xlsx") else "embedded_part_present"
            else:
                source = "referenced_part_missing"
    elif data is not None:
        source = "unresolved_workbook_reference"
    return {
        "title": " ".join(x.text for x in chart.findall(".//c:chart/c:title//a:t", NS) if x.text),
        "series": series,
        "data": source,
    }


def inspect(path):
    slides = []
    with ZipFile(path) as package:
        presentation = "ppt/presentation.xml"
        root = read_xml(package, presentation)
        slide_rels = relationships(package, presentation)
        for index, slide in enumerate(root.findall("p:sldIdLst/p:sldId", NS), 1):
            slide_part = destination(presentation, slide_rels[slide.attrib[f"{{{REL}}}id"]])
            contents = read_xml(package, slide_part)
            chart_rels = relationships(package, slide_part)
            charts = []
            for chart in contents.findall(".//p:graphicFrame/a:graphic/a:graphicData/c:chart", NS):
                rel = chart_rels.get(chart.attrib.get(f"{{{REL}}}id"))
                if rel and rel["Type"].endswith("/chart") and rel.get("TargetMode") != "External":
                    part = destination(slide_part, rel)
                    charts.append(chart_data(package, part) if part in package.NameToInfo else {"status": "missing_chart_part"})
                else:
                    charts.append({"status": "unresolved_chart_reference"})
            slides.append({"slide": index, "classic_charts": charts, "picture_count": len(contents.findall(".//p:pic", NS))})
    return slides


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx")
    args = parser.parse_args()
    print(json.dumps(inspect(args.pptx), ensure_ascii=False, indent=2))
