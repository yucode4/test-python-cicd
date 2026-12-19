from src.main import main

def test_main(capsys):
    main()

    captured = capsys.readouterr() #???
    assert captured.out == "Hello World!\nYuCode4?\n"
