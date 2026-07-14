from crewai import Agent, Crew, LLM, Process, Task

# Lokales Ollama-Modell (ollama muss laufen: `ollama serve`)
llm = LLM(model="ollama/llama3.2:3b", base_url="http://localhost:11434")

# --- Agents ---
researcher = Agent(
    role="Researcher",
    goal="Recherchiere präzise Fakten zum gegebenen Thema.",
    backstory="Du bist ein erfahrener Analyst mit Talent für klare Zusammenfassungen.",
    llm=llm,
    verbose=True,
)

writer = Agent(
    role="Writer",
    goal="Schreibe einen verständlichen kurzen Bericht basierend auf den Recherche-Ergebnissen.",
    backstory="Du bist ein erfahrener Redakteur, der komplexe Themen einfach erklärt.",
    llm=llm,
    verbose=True,
)

# --- Tasks ---
research_task = Task(
    description="Recherchiere die wichtigsten Fakten zu: {topic}",
    expected_output="Eine Liste mit 3–5 Kernfakten als Stichpunkte.",
    agent=researcher,
)

write_task = Task(
    description="Schreibe einen kurzen Bericht (max. 150 Wörter) auf Basis der Recherche-Ergebnisse.",
    expected_output="Ein verständlicher Kurzartikel auf Deutsch.",
    agent=writer,
)

# --- Crew ---
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    process=Process.sequential,
    verbose=True,
)


def main():
    result = crew.kickoff(inputs={"topic": "Quantencomputing"})
    print("\n" + "=" * 60)
    print("ERGEBNIS:")
    print("=" * 60)
    print(result)


if __name__ == "__main__":
    main()
