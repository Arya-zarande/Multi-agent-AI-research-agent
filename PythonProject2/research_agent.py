from ddgs import DDGS

def research_topic(query):
    results = []

    with DDGS() as ddgs:
        search_results = ddgs.text(query, max_results=5)

        for r in search_results:
            results.append(
                f"Title: {r['title']}\n"
                f"Description: {r['body']}\n"
                + "-" * 50
            )

    return "\n".join(results)
