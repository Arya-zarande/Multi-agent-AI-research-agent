from research_agent import research_topic
from summary_agent import summarize

topic = "Artificial Intelligence"

print("Researching...")

research_data = research_topic(topic)

print("Summarizing...")

summary = summarize(research_data)

print("\n" + "="*50)
print("SUMMARY")
print("="*50)

print(summary)