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


def render_design(name, design, radicals, title, width, height, transform, unit_scale, fitted):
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

    attrs = {
        "id": "word-" + name.lstrip("-"),
        "fill": "none",
        "stroke": "currentColor",
        "stroke-width": str(STROKE_WIDTH),
        "stroke-linecap": "round",
        "stroke-linejoin": "round",
    }
    if fitted:
        if "transform" in fitted:
            attrs["transform"] = fitted["transform"]
        group = ET.SubElement(root, f"{{{SVG}}}g", attrs)
        group.extend(geometry(fitted["geometry"]))
    else:
        # Explicit transforms place artwork already drawn in the output cell.
        local_scale = 1 if "transform" in design else unit_scale
        attrs["transform"] = design.get("transform", transform)
        attrs["stroke-width"] = f"{STROKE_WIDTH / local_scale:g}"
        group = ET.SubElement(root, f"{{{SVG}}}g", attrs)

        for use in design.get("uses", []):
            radical_name = use["radical"]
            if radical_name not in radicals:
                raise ValueError(f"Unknown radical {radical_name!r} in {name!r}")
            radical_group = geometry(radicals[radical_name])
            radical_transform = use.get("transform")
            target = ET.SubElement(group, f"{{{SVG}}}g", {"transform": radical_transform}) if radical_transform else group
            for element in radical_group:
                target.append(element)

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


def render_category(category, radicals, fitted, width, height, transform, unit_scale, filename_for=lambda name: name):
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
            render_design(name, design, radicals, f"Treenmun {labels[category]}: {name}", width, height, transform, unit_scale, fitted.get(name)),
            output / filename,
        )
        expected.add(filename)

    remove_stale_svgs(output, expected)
    print(f"Generated {len(expected)} {category} SVGs")


def generate_radicals(radicals, fitted):
    output = output_directory("radicals")
    expected = set()
    for name, markup in radicals.items():
        drawing = fitted.get(name, {})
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
        group.extend(geometry(drawing.get("geometry", markup)))
        filename = f"{name}.svg"
        write_tree(ET.ElementTree(root), output / filename)
        expected.add(filename)
    remove_stale_svgs(output, expected)
    print(f"Generated {len(expected)} radical SVGs")


def main():
    radicals = load_inventory("radicals")
    fitted = load_inventory("fitted")
    generate_radicals(radicals, fitted["radicals"])
    render_category("roots", radicals, fitted["roots"], 60, 80, "translate(0 10) scale(0.46875)", 0.46875)
    render_category("suffixes", radicals, fitted["suffixes"], 60, 60, "scale(0.46875)", 0.46875, lambda name: name.lstrip("-"))
    render_category("selectors", radicals, fitted["selectors"], 60, 60, "scale(0.46875)", 0.46875)
    render_category("grouping", radicals, fitted["grouping"], 40, 80, "translate(0 20) scale(0.3125)", 0.3125)


if __name__ == "__main__":
    main()
