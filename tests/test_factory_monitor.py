from conftest import run_notebook

NB = "factory_temperature_monitor.ipynb"


def test_sample_run():
    out = run_notebook(NB, ["1", "18", "45", "50", "2", "60", "95", "-1"])
    assert "Temperature recorded: 18" not in out
    assert "Temperature recorded: 45" in out
    assert "Temperature recorded: 50" in out
    assert "Temperature recorded: 60" in out
    assert out.count("Critical temperature detected!") == 1
    assert out.rstrip().endswith("Monitoring system stopped.")


def test_break_skips_remaining_machines():
    out = run_notebook(NB, ["3", "95", "-1"])
    assert "machine 2" not in out


def test_edges_recorded():
    out = run_notebook(NB, ["1", "20", "90", "19", "-1"])
    assert "Temperature recorded: 20" in out
    assert "Temperature recorded: 90" in out
    assert "Temperature recorded: 19" not in out


def test_91_is_critical():
    out = run_notebook(NB, ["1", "91", "-1"])
    assert "Critical temperature detected!" in out


def test_stop_immediately():
    assert run_notebook(NB, ["-1"]).strip().endswith("Monitoring system stopped.")
