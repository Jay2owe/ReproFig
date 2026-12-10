"""Replay compares reference targets, not randomly assigned SVG names."""
import pytest
from reprofig.render.vector import canonical_svg_display

SVG = '''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 10 10">
<metadata>ignored evidence</metadata><defs><clipPath id="clip-a"><rect width="8" height="8"/></clipPath>
<path id="point-a" d="M 0 0 L 1 1"/></defs>
<g id="line-a"><path d="M 0 0 L 5 5" clip-path="url(#clip-a)" style="stroke: #ff0000"/>
<use xlink:href="#point-a" x="3" y="4"/></g><text x="1" y="2">Measured value</text></svg>'''

def pair(tmp_path, change):
    left, right = tmp_path/'master.svg', tmp_path/'replay.svg'
    left.write_text(SVG, encoding='utf-8')
    right.write_text(change, encoding='utf-8')
    return canonical_svg_display(left), canonical_svg_display(right)

def test_random_reference_names_and_metadata_do_not_change_drawing(tmp_path):
    changed = SVG.replace('clip-a', 'p123456789').replace('point-a', 'm987654321').replace('line-a', 'line-b').replace('ignored evidence', 'new evidence')
    left, right = pair(tmp_path, changed)
    assert left == right

def test_spaces_between_text_spans_remain_visible_content(tmp_path):
    original = SVG.replace('Measured value', '<tspan>Measured</tspan> <tspan>value</tspan>')
    master, replay = tmp_path/'master.svg', tmp_path/'replay.svg'
    master.write_text(original, encoding='utf-8')
    replay.write_text(original.replace('</tspan> <tspan>', '</tspan><tspan>'), encoding='utf-8')
    assert canonical_svg_display(master) != canonical_svg_display(replay)

@pytest.mark.parametrize('old,new', [
    ('width="8"', 'width="7"'), ('M 0 0 L 1 1', 'M 0 0 L 2 2'),
    ('M 0 0 L 5 5', 'M 0 0 L 5 6'), ('#ff0000', '#0000ff'),
    ('Measured value', 'Different label'), ('viewBox="0 0 10 10"', 'viewBox="0 0 20 10"'),
    ('x="3"', 'x="4"'), ('x="1"', 'x="1.00000000001"')])
def test_actual_visible_changes_fail_exact_comparison(tmp_path, old, new):
    left, right = pair(tmp_path, SVG.replace(old, new))
    assert left != right

@pytest.mark.parametrize('changed', [
    SVG.replace('url(#clip-a)', 'url(#missing)'),
    SVG.replace('<rect width="8" height="8"/>', '<use xlink:href="#clip-a"/>'),
    SVG.replace('id="point-a"', 'id="clip-a"'),
    SVG.replace('<metadata>', '<!ENTITY x "unsafe"><metadata>')])
def test_invalid_reference_graph_refuses_comparison(tmp_path, changed):
    with pytest.raises(ValueError):
        pair(tmp_path, changed)


def test_actual_randomized_producer_reproduces_legacy_bindings(tmp_path, monkeypatch):
    import hashlib
    import test_reproduction
    from reprofig import reproduce_figure, verify_proof
    monkeypatch.setattr(test_reproduction, 'PRODUCER', test_reproduction.PRODUCER.replace(
        'matplotlib.rcParams["svg.hashsalt"] = "reprofig-reproduction-test"',
        'matplotlib.rcParams["svg.hashsalt"] = None'))
    bundle, master = test_reproduction._bundle(tmp_path)
    before = hashlib.sha256(master.read_bytes()).hexdigest()
    report_path = bundle/'verification/report.json'
    report = reproduce_figure(master, bundle_root=bundle, output_dir=bundle/'verification/reproduced',
        report_path=report_path, execute_trusted_producer=True)
    assert report.valid, report.to_dict()
    assert verify_proof(master, required=['figure_reproduced'], reproduction_report=report_path).valid
    assert hashlib.sha256(master.read_bytes()).hexdigest() == before


def test_changed_clip_definition_cannot_borrow_unchanged_mark_hashes(tmp_path):
    import xml.etree.ElementTree as ET
    from reprofig import extract_record
    from reprofig.reproduction import _compare_records
    from reprofig.render.svg_verify import verify_svg
    import test_reproduction
    _, master = test_reproduction._bundle(tmp_path)
    record = extract_record(master)
    tree = ET.parse(master)
    clip = next(element for element in tree.getroot().iter() if element.tag.endswith('}clipPath'))
    rectangle = next(iter(clip))
    rectangle.set('width', str(float(rectangle.get('width'))/2))
    replay = tmp_path/'changed.svg'
    tree.write(replay, encoding='utf-8', xml_declaration=True)
    # Existing legacy hashes cover the referencing mark, not its target.
    assert all(check.status == 'pass' for check in verify_svg(replay, record))
    status, _ = _compare_records(record, record, master_path=master, reproduced_path=replay)
    assert status == {'data_tables':'pass', 'statistics':'pass', 'display':'fail'}
