# STT Whisper

Aplikacja `STT Whisper` to prosty serwer FastAPI do transkrypcji mowy na tekst przy użyciu modelu OpenAI Whisper.

## Funkcje

- Webowy interfejs do przesyłania plików audio
- REST API do transkrypcji za pomocą endpointu `/transcribe`
- Obsługa modeli Whisper: `tiny`, `base`, `small`, `medium`, `large`
- Automatyczne ładowanie modelu przy starcie aplikacji
- Obsługa języka auto-detekcji oraz wymuszania konkretnego języka

## Wymagania

- Python 3.11+ lub zgodny z użytym środowiskiem
- `venv` do tworzenia wirtualnego środowiska
- zależności z `requirements.txt`

## Instalacja

1. Przejdź do katalogu projektu:
   ```bash
   cd STT-whishper
   ```

2. Utwórz środowisko wirtualne:
   ```bash
   python -m venv venv
   ```

3. Aktywuj środowisko:
   ```bash
   source venv/bin/activate
   ```

4. Zainstaluj zależności:
   ```bash
   pip install -r requirements.txt
   ```

## Uruchamianie

Aplikację możesz uruchomić przez skrypt `start.sh`:

```bash
chmod +x start.sh
./start.sh
```

Skrypt `start.sh` wykonuje następujące kroki:

- przechodzi do katalogu projektu
- aktywuje wirtualne środowisko `venv`
- uruchamia serwer Uvicorn (`uvicorn main:app --host 0.0.0.0 --port 8000 --reload`)

Jeżeli chcesz uruchomić aplikację bezpośrednio, możesz też wykonać:

```bash
source venv/bin/activate
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## Interfejs użytkownika

Po uruchomieniu otwórz przeglądarkę pod adresem:

```
http://localhost:8000/
```

Strona korzysta z pliku `static/index.html` i pozwala przesłać plik audio do transkrypcji.

## API

### POST /transcribe

Endpoint przyjmuje dane formularza `multipart/form-data`:

- `file` - przesyłany plik audio
- `model` - model Whisper (`tiny`, `base`, `small`, `medium`, `large`)
- `language` - język transkrypcji lub `auto`
- `task` - zadanie Whisper, np. `transcribe`

Przykład wywołania z `curl`:

```bash
curl -X POST "http://localhost:8000/transcribe" \
  -F "file=@audio.wav" \
  -F "model=base" \
  -F "language=auto" \
  -F "task=transcribe"
```

Odpowiedź JSON:

```json
{
  "text": "...transkrypcja...",
  "language": "..."
}
```

## Uwagi

- Model Whisper ładowany jest tylko raz i przechowywany w pamięci, aby przyspieszyć kolejne żądania.
- Jeśli chcesz zmienić domyślny port lub host, zaktualizuj skrypt `start.sh` lub uruchom bezpośrednio `uvicorn`.
