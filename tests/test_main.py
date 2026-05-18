from projekt02.llm_torch01 import main


def test_main_runs(capsys):
    main()
    captured = capsys.readouterr()
    output = captured.out
    assert "Projekt02 template is running" in output
    assert "nn01 ist running" in output
    assert "fertig durchgelaufen" in output
