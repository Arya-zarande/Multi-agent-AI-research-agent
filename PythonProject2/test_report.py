from research_agent import research_topic
from summary_agent import summarize
from report_agent import generate_pdf

topic = "Artificial Intelligence"

research = research_topic(topic)

summary = summarize(research)

pdf_file = generate_pdf(topic, summary)

print(f"PDF Generated: {pdf_file}")