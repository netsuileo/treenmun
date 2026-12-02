#!/usr/bin/env python3
"""Generate Treenmun symbol SVGs from the JSON design inventories."""

import json
import xml.etree.ElementTree as ET
from pathlib import Path

ET.register_namespace("", "http://www.w3.org/2000/svg")
SVG = "http://www.w3.org/2000/svg"
HERE = Path(__file__).resolve().parent
DESIGNS = HERE / "designs"
STROKE_WIDTH = 3
DOT_RADIUS = 3.5


def load_inventory(category):
    return json.loads((DESIGNS / f"{category}.json").read_text(encoding="utf-8"))


def output_directory(category):
    output = HERE / category
    output.mkdir(exist_ok=True)
    return output


def remove_stale_svgs(output, expected):
    for stale in output.glob("*.svg"):
        if stale.name not in expected:
            stale.unlink()


def svg_element(name, attributes=None):
    return ET.Element(f"{{{SVG}}}{name}", attributes or {})


def geometry(markup):
    return ET.fromstring(f'<g xmlns="{SVG}">{markup}</g>')


def render_design(name, design, radicals, title, width, height):
    width, height = design.get("size", (width, height))
    root = svg_element("svg", {
        "width": str(width),
        "height": str(height),
        "viewBox": f"0 0 {width} {height}",
        "role": "img",
        "aria-labelledby": "title description",
    })
    title_node = ET.SubElement(root, f"{{{SVG}}}title", {"id": "title"})
    title_node.text = title
    description = ET.SubElement(root, f"{{{SVG}}}desc", {"id": "description"})
    description.text = ". ".join(
        text for text in (design.get("meaning"), design.get("note")) if text
    )

    local_scale = design.get("unit_scale", 1)
    attrs = {
        "id": "word-" + name.lstrip("-"),
        "fill": "none",
        "stroke": "currentColor",
        "stroke-width": f"{STROKE_WIDTH / local_scale:g}",
        "stroke-linecap": "round",
        "stroke-linejoin": "round",
    }
    if "transform" in design:
        attrs["transform"] = design["transform"]
    group = ET.SubElement(root, f"{{{SVG}}}g", attrs)

    for use in design.get("uses", []):
        radical_name = use["radical"]
        if radical_name not in radicals:
            raise ValueError(f"Unknown radical {radical_name!r} in {name!r}")
        placement = {}
        if "transform" in use:
            placement["transform"] = use["transform"]
        # Keep the stroke weight when a placement resizes a radical.
        if "stroke_scale" in use:
            placement["stroke-width"] = f"{STROKE_WIDTH / (local_scale * use['stroke_scale']):g}"
        target = ET.SubElement(group, f"{{{SVG}}}g", placement) if placement else group
        target.extend(geometry(radicals[radical_name]["geometry"]))

    for path_data in design.get("paths", []):
        ET.SubElement(group, f"{{{SVG}}}path", {"d": path_data})
    for x, y in design.get("dots", []):
        ET.SubElement(group, f"{{{SVG}}}circle", {
            "cx": str(x),
            "cy": str(y),
            "r": f"{design.get('dot_radius', DOT_RADIUS) / local_scale:g}",
            "fill": "currentColor",
            "stroke": "none",
        })

    if design.get("proposed"):
        description.text += " Upper-right star marks this sign as proposed."
        root.remove(group)
        symbol = ET.SubElement(root, f"{{{SVG}}}g", {"id": group.attrib.pop("id")})
        symbol.append(group)
        mark = ET.SubElement(symbol, f"{{{SVG}}}g", {
            "fill": "none", "stroke": "currentColor", "stroke-linecap": "round",
        })
        ET.SubElement(mark, f"{{{SVG}}}path", {
            "d": "M53 3 V13 M48 8 H58 M49.5 4.5 L56.5 11.5 M56.5 4.5 L49.5 11.5",
            "stroke-width": "1.25",
        })

    return ET.ElementTree(root)


def write_tree(tree, target):
    ET.indent(tree, space="  ")
    target.write_text(ET.tostring(tree.getroot(), encoding="unicode") + "\n", encoding="utf-8")


def render_category(category, radicals, width, height, filename_for=lambda name: name):
    designs = load_inventory(category)
    output = output_directory(category)
    expected = set()

    labels = {"roots": "root", "suffixes": "suffix", "selectors": "selector", "grouping": "delimiter"}
    for name, design in designs.items():
        if not (design.get("uses") or design.get("paths") or design.get("dots")):
            if category != "roots":
                raise ValueError(f"Missing geometry for {category}/{name}")
            print(f"Skipping root {design.get('sound') or name}: no glyph design")
            continue
        filename = f"{filename_for(name)}.svg"
        write_tree(
            render_design(name, design, radicals, f"Treenmun {labels[category]}: {name}", width, height),
            output / filename,
        )
        expected.add(filename)

    remove_stale_svgs(output, expected)
    print(f"Generated {len(expected)} {category} SVGs")


def generate_radicals(radicals):
    output = output_directory("radicals")
    expected = set()
    for name, drawing in radicals.items():
        width, height = drawing.get("size", (128, 128))
        root = svg_element("svg", {
            "width": str(width),
            "height": str(height),
            "viewBox": f"0 0 {width} {height}",
            "role": "img",
            "aria-labelledby": "title",
        })
        title = ET.SubElement(root, f"{{{SVG}}}title", {"id": "title"})
        title.text = f"Treenmun radical: {name}"
        group = ET.SubElement(root, f"{{{SVG}}}g", {
            "fill": "none",
            "stroke": "currentColor",
            "stroke-width": str(STROKE_WIDTH),
            "stroke-linecap": "round",
            "stroke-linejoin": "round",
        })
        if "transform" in drawing:
            group.set("transform", drawing["transform"])
        group.extend(geometry(drawing["geometry"]))
        filename = f"{name}.svg"
        write_tree(ET.ElementTree(root), output / filename)
        expected.add(filename)
    remove_stale_svgs(output, expected)
    print(f"Generated {len(expected)} radical SVGs")


def main():
    radicals = load_inventory("radicals")
    generate_radicals(radicals)
    render_category("roots", radicals, 60, 80)
    render_category("suffixes", radicals, 60, 60, lambda name: name.lstrip("-"))
    render_category("selectors", radicals, 60, 60)
    render_category("grouping", radicals, 40, 80)


if __name__ == "__main__":
    main()
