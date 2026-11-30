#!/usr/bin/env python3
"""Copy the canonical reference SVG artwork into categorized symbol folders.

The design JSON inventories currently do not encode all of the fitted geometry
and metadata in the reference SVGs. Keep the reference artwork as the canonical
rendering source until the inventories are brought into exact parity.
"""

import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

ET.register_namespace("", "http://www.w3.org/2000/svg")

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REFERENCE_SVG = PROJECT / "svg"
REFERENCE_RADICALS = PROJECT / "radicals"
DESIGNS = HERE / "designs"


def load_inventory(category):
    return json.loads((DESIGNS / f"{category}.json").read_text(encoding="utf-8"))


def output_directory(category):
    output = HERE / category
    output.mkdir(exist_ok=True)
    return output


def copy_reference(reference, target):
    if not reference.is_file():
        return target.is_file()
    if reference.resolve() != target.resolve():
        shutil.copyfile(reference, target)
    return True


def remove_stale_svgs(output, expected):
    for stale in output.glob("*.svg"):
        if stale.name not in expected:
            stale.unlink()


def set_viewport(root, width, height):
    root.set("width", str(width))
    root.set("height", str(height))
    root.set("viewBox", f"0 0 {width} {height}")


def write_svg_tree(tree, target):
    tree.write(target, encoding="unicode", xml_declaration=False)


def copy_category(category, source_name):
    inventory = load_inventory(category)
    output = output_directory(category)

    expected = set()
    for form in inventory:
        filename = form.lstrip("-") if category == "suffixes" else form
        source_filename = f"{source_name}{filename}.svg"
        reference = REFERENCE_SVG / source_filename
        target = output / f"{filename}.svg"
        if not copy_reference(reference, target):
            raise FileNotFoundError(f"Missing reference artwork: {reference}")
        if category == "selectors":
            tree = ET.parse(target)
            set_viewport(tree.getroot(), 60, 60)
            write_svg_tree(tree, target)
        expected.add(target.name)

    remove_stale_svgs(output, expected)


def copy_radicals():
    inventory = load_inventory("radicals")
    output = output_directory("radicals")

    expected = set()
    for name, element in inventory.items():
        reference = REFERENCE_RADICALS / f"{name}.svg"
        target = output / f"{name}.svg"
        if not copy_reference(reference, target):
            target.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" '
                f'role="img" aria-label="Treenmun radical: {name}">\n'
                '  <g fill="none" stroke="currentColor" stroke-width="3" '
                f'stroke-linecap="round" stroke-linejoin="round">\n    {element}\n'
                '  </g>\n</svg>\n',
                encoding="utf-8",
            )
        expected.add(target.name)

    remove_stale_svgs(output, expected)


def generate_grouping():
    designs = load_inventory("grouping")
    radical_path = HERE / "radicals" / "grouping-parenthesis.svg"
    radical = ET.parse(radical_path).getroot()
    radical_shape = next((element for element in radical.iter() if element.tag.endswith("path")), None)
    if radical_shape is None:
        raise ValueError(f"No path in grouping radical: {radical_path}")

    output = output_directory("grouping")
    for name, design in designs.items():
        if name in ("ka", "tu"):
            target = output / f"{name}.svg"
            reference = REFERENCE_SVG / target.name
            source = reference if reference.is_file() else target
            if not source.is_file():
                raise FileNotFoundError(f"Missing reference grouping symbol: {reference}")
            tree = ET.parse(source)
            root = tree.getroot()
            set_viewport(root, 40, 80)
            group = next((element for element in root.iter()
                          if element.tag.endswith("g") and element.get("id") == f"word-{name}"), None)
            if group is None:
                raise ValueError(f"Missing word-{name} group in {source}")
            group.set("transform", "scale(0.666667 1)")
            write_svg_tree(tree, target)
            continue
        use = design["uses"][0]
        transform = use.get("transform")
        shape = ET.Element("path", radical_shape.attrib)
        if transform:
            inner_group = ET.Element("g", {"transform": transform})
            inner_group.append(shape)
            content = ET.tostring(inner_group, encoding="unicode")
        else:
            content = ET.tostring(shape, encoding="unicode")
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="80" '
            'viewBox="0 0 40 80" role="img" aria-labelledby="title description">\n'
            f'  <title id="title">Treenmun {name}</title>\n'
            f'  <desc id="description">{design["note"]}</desc>\n'
            f'  <defs><g fill="none" stroke="currentColor" stroke-width="3" '
            f'stroke-linecap="round" stroke-linejoin="round" id="word-{name}" '
            f'transform="scale(0.666667 1)">{content}</g></defs>\n'
            f'  <use href="#word-{name}" />\n</svg>\n'
        )
        (output / f"{name}.svg").write_text(svg, encoding="utf-8")


def append_radical(group, radical_name, transform=None):
    radical_path = HERE / "radicals" / f"{radical_name}.svg"
    radical_root = ET.parse(radical_path).getroot()
    radical_group = next((element for element in radical_root.iter()
                          if element.tag.endswith("g") and element.get("id") is None), None)
    if radical_group is None:
        radical_group = next((element for element in radical_root.iter()
                              if element.tag.endswith("g")), None)
    if radical_group is None:
        raise ValueError(f"No drawable group in radical: {radical_path}")
    target = ET.SubElement(group, f"{{http://www.w3.org/2000/svg}}g") if transform else group
    if transform:
        target.set("transform", transform)
    for element in radical_group:
        target.append(ET.fromstring(ET.tostring(element, encoding="unicode")))


def render_design(name, design, title):
    root = ET.Element(f"{{http://www.w3.org/2000/svg}}svg", {
        "width": "60", "height": "80", "viewBox": "0 0 60 80",
        "role": "img", "aria-labelledby": "title description",
    })
    title_node = ET.SubElement(root, f"{{http://www.w3.org/2000/svg}}title", {"id": "title"})
    title_node.text = title
    description = ET.SubElement(root, f"{{http://www.w3.org/2000/svg}}desc", {"id": "description"})
    description.text = design.get("meaning", "") + ". " + design["note"]
    definitions = ET.SubElement(root, f"{{http://www.w3.org/2000/svg}}defs")
    group = ET.SubElement(definitions, f"{{http://www.w3.org/2000/svg}}g", {
        "id": f"word-{name}", "fill": "none", "stroke": "currentColor",
        "stroke-width": "3", "stroke-linecap": "round", "stroke-linejoin": "round",
    })

    for use in design.get("uses", []):
        append_radical(group, use["radical"], use.get("transform"))
    for path_data in design.get("paths", []):
        ET.SubElement(group, f"{{http://www.w3.org/2000/svg}}path", {"d": path_data})
    for x, y in design.get("dots", []):
        ET.SubElement(group, f"{{http://www.w3.org/2000/svg}}circle", {
            "cx": str(x), "cy": str(y), "r": "3.5", "fill": "currentColor", "stroke": "none",
        })
    ET.SubElement(root, f"{{http://www.w3.org/2000/svg}}use", {"href": f"#word-{name}"})
    return ET.ElementTree(root)



def generate_roots_without_sound():
    roots = load_inventory("roots")
    output = output_directory("roots")
    for name, design in roots.items():
        if design.get("sound", name) is None:
            target = output / f"{name}.svg"
            write_svg_tree(render_design(name, design, f"Treenmun root: {name}"), target)


def main():
    copy_radicals()
    generate_grouping()
    generate_roots_without_sound()
    copy_category("roots", "")
    copy_category("suffixes", "suffix-")
    copy_category("selectors", "selector-")


if __name__ == "__main__":
    main()
