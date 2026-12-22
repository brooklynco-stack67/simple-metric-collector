from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_4149b4():
    raw = [" cache ", "pulse\n", "  ", "delta"]
    assert process_data(raw) == ["cache", "pulse", "delta"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
