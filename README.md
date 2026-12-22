# Hello World Printer

Aplikacja Flask wyświetla imię i powitanie. Endpoint `/outputs` podaje listę formatów.
Wybierz format parametrem `output`, np. `/?output=plain_uppercase`.

## Instalacja

W katalogu projektu utwórz środowisko Pythona i aktywuj je w Git Bash na Windows.

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt -r test_requirements.txt
```

Na Linuxie i macOS użyj `source .venv/bin/activate`. W PowerShell użyj
`.\.venv\Scripts\Activate.ps1`. Aktywację powtórz w każdej nowej sesji.

## Uruchomienie i weryfikacja

Uruchom `python main.py` i otwórz http://127.0.0.1:5000/ w przeglądarce.
W drugim terminalu Git Bash sprawdź odpowiedzi.

```bash
curl -f http://127.0.0.1:5000/
curl -f http://127.0.0.1:5000/outputs
curl -f 'http://127.0.0.1:5000/?output=json'
```

Zatrzymaj serwer przez Ctrl+C. W aktywnym środowisku uruchom testy
poleceniem `python -m pytest -v -s`. Polecenie `deactivate` zamyka środowisko.
