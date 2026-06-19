from google import genai
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import requests
import os
import json

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Blog URL
url = "https://www.langchain.com/blog/langsmith-cli-skills"

# Fetch article
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    blog_content = soup.get_text(separator=" ", strip=True)

    print(f"Fetched {len(blog_content.split())} words from article.")

except Exception as e:
    print(f"Error fetching article: {e}")
    exit()

# Summarization prompt
prompt = f"""
Summarize the following blog.

Requirements:
- Maximum 300 words
- Maximum 20 sentences
- Preserve all important technical details
- Include key metrics, tools, installation methods, and future plans
- Use professional language

Blog:
{blog_content}
"""

# Generate summary
try:
    result = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    summary = result.text

except Exception as e:
    print(f"Error generating summary: {e}")
    exit()

# Calculate metrics
word_count = len(summary.split())
sentence_count = len(
    [s for s in summary.replace("!", ".").replace("?", ".").split(".") if s.strip()]
)

# Display summary
print("\nGenerated Summary:\n")
print(summary)

print("\nSummary Statistics:")
print(f"Word Count: {word_count}")
print(f"Sentence Count: {sentence_count}")

# Save summary
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write(summary)

# Save metadata
output = {
    "source_url": url,
    "input_word_count": len(blog_content.split()),
    "summary_word_count": word_count,
    "summary_sentence_count": sentence_count,
    "summary": summary
}

with open("output.json", "w", encoding="utf-8") as file:
    json.dump(output, file, indent=4)

# Self Evaluation (Bonus AI Feature)
evaluation_prompt = f"""
Evaluate the following summary.

Check:
1. Accuracy
2. Coverage of key points
3. Clarity

Give a short evaluation with strengths and improvements.

Summary:
{summary}
"""

try:
    evaluation_result = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=evaluation_prompt
    )

    evaluation = evaluation_result.text

    with open("evaluation.txt", "w", encoding="utf-8") as file:
        file.write(evaluation)

except Exception as e:
    print(f"Error generating evaluation: {e}")

print("\nFiles Generated:")
print("✓ summary.txt")
print("✓ output.json")
print("✓ evaluation.txt")

print("\nAssignment completed successfully.")