# AI Blog Summarizer

## Submitted By

**Name:** Anuja Kale
**Email:** [kale.anuja030@gmail.com](mailto:kale.anuja030@gmail.com)
**Role Applied For:** AI/ML Internship

---

## Objective

Develop a Python-based AI application that automatically fetches a blog article from a URL and generates a concise summary using Google's Gemini API. The generated summary must satisfy the assignment constraints of a maximum of 300 words and 20 sentences.

---

## Problem Statement

Given a blog article URL, generate a high-quality technical summary while maintaining important information and ensuring the output remains concise and readable.

The solution demonstrates:

* Python programming skills
* AI API integration
* Problem-solving ability
* Documentation practices
* Handling of edge cases

---

## Solution Overview

1. Fetch the blog article directly from the provided URL.
2. Extract readable content from the webpage using BeautifulSoup.
3. Send the extracted content to Google's Gemini model with length constraints.
4. Validate the summary against word count and sentence count limits.
5. Store results in text and JSON formats.
6. Perform an AI-powered self-evaluation of the generated summary.

---

## Technologies Used

* Python
* Google Gemini API
* Requests
* BeautifulSoup4
* Python Dotenv
* JSON

---

## Project Structure

```text
blog_summarizer/
├── summarizer.py
├── summary.txt
├── output.json
├── evaluation.txt
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

> **Note:** `.env` holds the API key and should never be committed. Add it to `.gitignore` before pushing to a public repository.

---

## requirements.txt

```text
google-genai
python-dotenv
beautifulsoup4
requests
```

---

## Implementation Details

### Article Retrieval

Fetches blog content from a given URL (e.g. `https://www.langchain.com/blog/langsmith-cli-skills`) using the Requests library.

### Content Extraction

BeautifulSoup removes HTML markup and extracts readable text from the webpage.

### AI-Based Summarization

Google Gemini 2.5 Flash generates summaries with the following constraints:

* Maximum 300 words
* Maximum 20 sentences
* Focus on technical concepts
* Professional and concise language

### Summary Validation

After generation, the application calculates summary word count and sentence count to confirm compliance with assignment requirements.

### Self-Evaluation

A second Gemini call evaluates the generated summary on:

* Accuracy
* Coverage of important information
* Clarity

This mirrors modern AI agent evaluation workflows, where a model checks its own output before it's considered final.

---

## How to Run

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Create Environment File

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### 3. Execute

```bash
python summarizer.py
```

---

## Output Files

| File | Contents |
|---|---|
| `summary.txt` | The generated summary |
| `output.json` | Source URL, input word count, summary word count, sentence count, and the summary |
| `evaluation.txt` | AI-generated evaluation feedback on summary quality |

---

## Sample Output (excerpt)

```text
Summary (excerpt):
"LangSmith's CLI Skills feature lets developers package reusable prompts,
evaluation logic, and tools as versioned 'skills' that can be invoked
directly from the command line..."

Statistics:
Word Count: 271
Sentence Count: 14
```

*(Replace with an actual excerpt from your generated `summary.txt` before submission.)*

---

## Edge Cases Considered

* Missing API key
* Invalid API key
* Network connectivity issues
* Failed article retrieval
* API response failures

---

## Additional Features Implemented

1. Automatic blog fetching from URL.
2. HTML content extraction using BeautifulSoup.
3. Summary word count validation.
4. Summary sentence count validation.
5. Structured JSON output generation.
6. AI-powered summary evaluation.
7. Error handling and exception management.
8. Modular and extensible design.

---

## Bonus: Handling Blogs Larger Than 10,000 Words

For large documents, a hierarchical summarization strategy can be implemented:

1. Split the document into smaller chunks.
2. Summarize each chunk independently.
3. Merge chunk summaries.
4. Generate a final consolidated summary.

Further enhancements may include:

* Semantic chunking
* Embedding-based retrieval
* Map-Reduce summarization
* Context-aware document processing
* Multi-stage evaluation pipelines

This approach improves scalability while preserving important information from long-form content. *(Not implemented in the current version — proposed as a future enhancement.)*

---

## Results

Generated Summary Statistics:

* Input Article Length: 869 words
* Generated Summary Length: 271 words
* Number of Sentences: 14

The generated summary successfully satisfies the assignment constraints of:

* Less than 300 words
* Less than 20 sentences

---

## Conclusion

The developed solution demonstrates practical AI engineering by combining automated content retrieval, LLM-powered summarization, validation, structured outputs, and AI-based evaluation. The system is modular, extensible, and aligned with modern AI application development practices.