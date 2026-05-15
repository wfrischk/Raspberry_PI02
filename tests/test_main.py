from projekt02.llm_torch01 import main


def test_main_runs(capsys):
    main()
    captured = capsys.readouterr()
    assert captured.out.strip() == "Projekt02 template is running"
