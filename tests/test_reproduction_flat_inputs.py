from pathlib import Path
import hashlib
import subprocess
import sys

import pytest

from reprofig import reproduce_figure, verify_proof
from reprofig.reproduction import ReproductionPolicy
from reprofig.reproduction import _contained_input, _input_link, _safe_relative
from test_reproduction import PRODUCER


def flat_bundle(tmp_path):
    bundle = tmp_path / 'flat bundle'
    bundle.mkdir()
    producer = (PRODUCER.replace('Path(__file__).resolve().parents[1]', 'Path(__file__).resolve().parent')
                .replace('bundle / "data" / "src" / "input.csv"', 'bundle / "src_input.csv"')
                .replace('code/plot.py', 'plot.py')
                .replace('fig/chart.svg', 'chart.svg')
                .replace('bundle / "fig" / "chart.svg"', 'bundle / "chart.svg"'))
    (bundle / 'plot.py').write_text(producer, encoding='utf-8')
    (bundle / 'src_input.csv').write_text('x,y\n0,1\n1,3\n2,2\n', encoding='utf-8')
    subprocess.run([sys.executable, 'plot.py'], cwd=bundle, check=True, capture_output=True)
    return bundle, bundle / 'chart.svg'


def test_flat_declared_input_reproduces_and_verifies_without_changing_master(tmp_path):
    bundle, master = flat_bundle(tmp_path)
    before = hashlib.sha256(master.read_bytes()).hexdigest()
    report_path = bundle / 'verification/report.json'
    report = reproduce_figure(master, bundle_root=bundle,
                              output_dir=bundle / 'verification/reproduced',
                              report_path=report_path, execute_trusted_producer=True)
    assert report.valid, report.to_dict()
    assert hashlib.sha256(master.read_bytes()).hexdigest() == before
    assert verify_proof(master, required=['figure_reproduced'], reproduction_report=report_path).valid


@pytest.mark.parametrize('change', ['missing', 'changed'])
def test_flat_missing_or_changed_input_never_executes(tmp_path, monkeypatch, change):
    bundle, master = flat_bundle(tmp_path)
    source = bundle / 'src_input.csv'
    if change == 'missing':
        source.unlink()
    else:
        source.write_text('x,y\n0,999\n', encoding='utf-8')
    def refuse(*args, **kwargs):
        pytest.fail('producer executed with unavailable or changed input')
    monkeypatch.setattr('reprofig.reproduction.subprocess.run', refuse)
    report = reproduce_figure(master, bundle_root=bundle, output_dir=bundle / 'verification',
                              execute_trusted_producer=True)
    assert not report.valid
    assert report.execution_status == ('unavailable' if change == 'missing' else 'fail')
    assert ('missing' if change == 'missing' else 'hash differs') in report.messages['execution']


def test_input_budget_counts_declared_flat_inputs_and_embedded_producer(tmp_path, monkeypatch):
    bundle, master = flat_bundle(tmp_path)
    def refuse(*args, **kwargs):
        pytest.fail('producer executed above input budget')
    monkeypatch.setattr('reprofig.reproduction.subprocess.run', refuse)
    with pytest.raises(ValueError, match='byte limit'):
        reproduce_figure(master, bundle_root=bundle, output_dir=bundle / 'verification',
                         policy=ReproductionPolicy(max_input_bytes=1), execute_trusted_producer=True)


@pytest.mark.parametrize('name', ['../outside.csv', '/outside.csv', 'C:/outside.csv', 'a/../../outside.csv'])
def test_declared_input_cannot_escape_bundle(name):
    with pytest.raises(ValueError, match='safe bundle-relative'):
        _safe_relative(name, label='source input')


def test_linked_parent_is_rejected_before_input_is_opened(tmp_path, monkeypatch):
    root = tmp_path / 'bundle'
    root.mkdir()
    linked = root / 'linked'
    monkeypatch.setattr('reprofig.reproduction._input_link', lambda path: path == linked)
    with pytest.raises(ValueError, match='contains a link'):
        _contained_input(root, Path('linked/input.csv'))


def test_junction_detection_uses_portable_reparse_metadata(tmp_path, monkeypatch):
    from types import SimpleNamespace
    monkeypatch.setattr(Path, 'is_symlink', lambda path: False)
    monkeypatch.setattr(Path, 'lstat', lambda path: SimpleNamespace(st_reparse_tag=0xA0000003))
    assert _input_link(tmp_path / 'junction')


def test_input_budget_is_cumulative_across_producer_table_and_source(tmp_path, monkeypatch):
    from reprofig import extract_record
    bundle, master = flat_bundle(tmp_path)
    record = extract_record(master)
    total = len(record.reproduction['script'].encode('utf-8'))
    total += sum(len(table.contents.encode('utf-8')) for table in record.data_tables if table.contents is not None)
    total += (bundle / 'src_input.csv').stat().st_size
    def refuse(*args, **kwargs):
        pytest.fail('producer executed above cumulative input budget')
    monkeypatch.setattr('reprofig.reproduction.subprocess.run', refuse)
    with pytest.raises(ValueError, match='byte limit'):
        reproduce_figure(master, bundle_root=bundle, output_dir=bundle / 'verification',
                         policy=ReproductionPolicy(max_input_bytes=total - 1), execute_trusted_producer=True)
