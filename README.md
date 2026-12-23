# Hello World Printer

Projekt zaliczeniowy z przedmiotu Narzędzia do automatyzacji budowy oprogramowania.

Autor zmian: Paweł (Krrritu)

## 1. Opis projektu

Aplikacja internetowa napisana w języku Python z wykorzystaniem
frameworka Flask. Umożliwia wyświetlanie powitania wraz z imieniem
użytkownika w różnych formatach.

W ramach projektu zautomatyzowano proces instalacji zależności,
sprawdzania jakości kodu, wykonywania testów, budowania obrazu Docker
oraz wdrażania aplikacji do Azure Container Apps.

## 2. Wykorzystane technologie

- Python 3.12
- Flask
- Git i GitHub
- GNU Make
- Pytest
- Flake8
- Docker
- Docker Hub
- CircleCI
- Microsoft Azure Container Apps

## 3. Instalacja projektu

Sklonowanie repozytorium:

```bash
git clone https://github.com/Krrritu/2026_I_N_INFih_LA.git
cd 2026_I_N_INFih_LA
```

Utworzenie środowiska wirtualnego:

```bash
python -m venv .venv
```

Aktywacja środowiska w Windows (Git Bash):

```bash
source .venv/Scripts/activate
```

Aktywacja środowiska w Linux/macOS:

```bash
source .venv/bin/activate
```

Aktywacja środowiska w PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Jeżeli wykonywanie skryptów PowerShell jest zablokowane,
można wskazać katalog środowiska wirtualnego w bieżącej sesji:

```powershell
$env:Path="$PWD\.venv\Scripts;$env:Path"
```

Instalacja wymaganych zależności:

```bash
make deps
```

## 4. Uruchomienie aplikacji

```bash
make run
```

Aplikacja jest dostępna lokalnie pod adresem:

http://127.0.0.1:5000/

Domyślna odpowiedź:

```text
Paweł Hello World!
```

## 5. Obsługiwane formaty odpowiedzi

| Parametr output | Opis |
|---|---|
| plain | Zwykły tekst |
| plain_uppercase | Tekst zapisany wielkimi literami |
| plain_lowercase | Tekst zapisany małymi literami |
| json | Dane w formacie JSON |
| xml | Dane w formacie XML |

Lista dostępnych formatów:

```bash
curl http://127.0.0.1:5000/outputs
```

### Format JSON

```bash
curl "http://127.0.0.1:5000/?output=json"
```

Przykładowa odpowiedź:

```json
{
  "imie": "Paweł",
  "msg": "Hello World!"
}
```

### Format XML

```bash
curl "http://127.0.0.1:5000/?output=xml"
```

Przykładowa odpowiedź:

```xml
<greetings>
  <name>Paweł</name>
  <msg>Hello World!</msg>
</greetings>
```

### Własne imię użytkownika

Parametr name pozwala zmienić imię wyświetlane przez aplikację.

```bash
curl "http://127.0.0.1:5000/?name=apolonia&output=json"
```

Przykładowa odpowiedź:

```json
{
  "imie": "apolonia",
  "msg": "Hello World!"
}
```

W przypadku braku parametru name aplikacja wykorzystuje
domyślne imię Paweł.

Do generowania odpowiedzi JSON wykorzystano bibliotekę json,
natomiast do generowania XML bibliotekę xml.etree.ElementTree.

## 6. Makefile

W projekcie zastosowano Makefile jako wspólny punkt uruchamiania
najważniejszych operacji (Single Point of Entry).

| Polecenie | Działanie |
|---|---|
| make deps | Instalacja zależności |
| make lint | Sprawdzenie jakości kodu przy użyciu Flake8 |
| make test | Uruchomienie testów automatycznych |
| make run | Uruchomienie aplikacji lokalnie |
| make docker_build | Budowanie obrazu Docker |
| make docker_run | Uruchomienie kontenera |
| make docker_push | Publikacja obrazu na Docker Hub |
| make test_smoke | Sprawdzenie dostępności aplikacji |

Zastosowanie wspólnego punktu uruchamiania upraszcza pracę
z projektem. Programista oraz serwer CI/CD mogą korzystać
z tych samych poleceń, co ogranicza ryzyko błędów
i ułatwia utrzymanie projektu.

## 7. Testy automatyczne

Testy zostały przygotowane z wykorzystaniem biblioteki pytest.

Uruchomienie testów:

```bash
make test
```

Sprawdzenie jakości kodu:

```bash
make lint
```

Test dostępności uruchomionej aplikacji:

```bash
make test_smoke
```

Projekt zawiera 13 testów automatycznych obejmujących między innymi:

- generowanie zwykłego tekstu,
- zamianę wielkości liter,
- poprawność struktury JSON i XML,
- obsługę znaków specjalnych,
- obsługę własnego imienia użytkownika,
- listę dostępnych formatów,
- obsługę nieznanego formatu.

## 8. Docker

Do konteneryzacji aplikacji wykorzystano Dockerfile
bazujący na obrazie python:3.12-slim.

Budowanie obrazu:

```bash
make docker_build
```

Uruchomienie kontenera:

```bash
make docker_run
```

Sprawdzenie działających kontenerów:

```bash
docker ps
```

Wyświetlenie logów:

```bash
docker logs hello-world-printer-dev
```

Zatrzymanie i usunięcie kontenera:

```bash
docker stop hello-world-printer-dev
docker rm hello-world-printer-dev
```

### Docker Hub

Obraz aplikacji jest publikowany w publicznym repozytorium:

https://hub.docker.com/r/krrritu/hello-world-printer

Pobranie i uruchomienie gotowego obrazu:

```bash
docker pull krrritu/hello-world-printer:latest
docker run --rm -p 5000:5000 krrritu/hello-world-printer:latest
```

Publikacja obrazu jest realizowana automatycznie przez CircleCI.
Polecenie make docker_push korzysta ze zmiennych środowiskowych
USERNAME, DOCKER_PASSWORD oraz TAGNAME.

## 9. Continuous Integration i Continuous Deployment

Konfiguracja procesu CI/CD znajduje się w pliku:

```text
.circleci/config.yml
```

Workflow build-deploy składa się z dwóch głównych zadań
wykonywanych dla gałęzi master.

### build-and-test

- Pobranie kodu źródłowego z repozytorium.
- Instalacja zależności.
- Sprawdzenie kodu przy użyciu Flake8.
- Uruchomienie testów automatycznych.
- Budowanie obrazu Docker.
- Uruchomienie kontenera i wykonanie smoke testu.
- Sprawdzenie działania kontenera po ponownym uruchomieniu.
- Publikacja obrazu na Docker Hub.
- Ponowne pobranie obrazu i sprawdzenie odpowiedzi HTTP.

W konfiguracji włączono Docker Layer Caching, który umożliwia
ponowne wykorzystanie wcześniej zbudowanych warstw obrazu.

Każdy publikowany obraz otrzymuje tag latest oraz tag
odpowiadający identyfikatorowi SHA commita.

### deploy

- Logowanie do Azure z wykorzystaniem OIDC.
- Aktualizacja aplikacji w Azure Container Apps.
- Weryfikacja dostępności publicznego adresu aplikacji.

Wdrożenie jest wykonywane po pomyślnym zakończeniu
zadania build-and-test na gałęzi master.

Dla pozostałych gałęzi wykonywane jest zadanie test-branch,
które sprawdza kod i kontener bez publikacji oraz wdrożenia.

### Schemat procesu

```text
GitHub
  |
  v
CircleCI
  |
  v
Instalacja zależności, lint i testy
  |
  v
Budowanie i testowanie obrazu Docker
  |
  v
Docker Hub
  |
  v
Azure Container Apps
  |
  v
Smoke test publicznej aplikacji
```

## 10. Microsoft Azure

Aplikacja została wdrożona w usłudze Azure Container Apps.

| Zasób | Nazwa |
|---|---|
| Grupa zasobów | hello-rg |
| Środowisko | hello-env |
| Aplikacja | hello-world-printer |
| Managed Identity | circleci-deployer |
| Region | Germany West Central |
| Port aplikacji | 5000 |

Do uwierzytelniania CircleCI w Azure wykorzystano mechanizm
OpenID Connect (OIDC) oraz zarządzaną tożsamość z uprawnieniami
ograniczonymi do grupy zasobów hello-rg.

Dane uwierzytelniające nie są przechowywane w kodzie źródłowym.

Publiczny adres aplikacji:

https://hello-world-printer.blueflower-dbe2ff67.germanywestcentral.azurecontainerapps.io/

## 11. Struktura projektu

```text
.
├── .circleci/
│   └── config.yml
├── hello_world/
│   ├── __init__.py
│   ├── formater.py
│   └── views.py
├── test/
│   ├── test_formater.py
│   └── test_views.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── Makefile
├── main.py
├── README.md
├── requirements.txt
└── test_requirements.txt
```

- hello_world – kod źródłowy aplikacji.
- formater.py – funkcje przygotowujące odpowiedzi.
- views.py – obsługa zapytań HTTP.
- test – testy automatyczne.
- Dockerfile – instrukcje budowania obrazu.
- Makefile – automatyzacja poleceń.
- config.yml – konfiguracja procesu CI/CD.
- requirements.txt – zależności aplikacji.
- test_requirements.txt – zależności testowe.

## 12. Formaty danych i dokumentacji

W projekcie wykorzystano kilka formatów danych i dokumentacji:

- JSON – format wymiany danych wykorzystujący pary klucz-wartość.
- XML – format opisujący strukturę danych za pomocą znaczników.
- YAML – format konfiguracji wykorzystujący wcięcia,
  zastosowany w konfiguracji CircleCI.
- Markdown – format przeznaczony do tworzenia dokumentacji,
  wykorzystany w pliku README.md.