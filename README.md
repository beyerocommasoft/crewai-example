# crewAI – Minimales Beispiel mit Ollama

Zwei Agents (`Researcher` + `Writer`) arbeiten sequenziell zusammen,
um einen kurzen Bericht zu einem Thema zu erstellen – vollständig lokal via Ollama.

## Voraussetzungen

- [uv](https://docs.astral.sh/uv/) installiert
- [Ollama](https://ollama.com) installiert und das Modell `llama3.2` verfügbar

```bash
# Ollama-Modell einmalig laden
ollama pull llama3.2

# Ollama-Server starten (falls nicht als Dienst aktiv)
ollama serve
```

## Setup

```bash
# Abhängigkeiten installieren
uv sync
```

## Ausführen

```bash
uv run python main.py
```

Das Thema kann in `main.py` in der `crew.kickoff(inputs={"topic": "..."})` Zeile angepasst werden.

## Projektstruktur

```
crewai-example/
├── main.py          # Agents, Tasks und Crew
├── pyproject.toml   # Abhängigkeiten (uv)
└── README.md
```

## Konzepte

| Begriff | Bedeutung |
|---------|-----------|
| **Agent** | Autonom handelnde KI-Rolle mit Ziel und Hintergrundgeschichte |
| **Task** | Konkrete Aufgabe, die ein Agent erledigt |
| **Crew** | Gruppe von Agents, die Tasks gemeinsam abarbeiten |
| **Process** | Ablaufreihenfolge (`sequential` oder `hierarchical`) |
