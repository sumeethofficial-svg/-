"""
Interview Transcript Summarizer
Usage: python summarizer.py <transcript_file>
Requires: GEMINI_API_KEY environment variable
"""

import sys
import os
import google.generativeai as genai

SYSTEM_PROMPT = """You are an expert technical recruiter and talent analyst. Your task is to analyze interview transcripts and produce structured candidate summaries.

When given a transcript, output EXACTLY the following three sections with these headers:

## 1. Topics Covered
List the main themes discussed (4–8 bullet points). Be specific — name the actual skills, tools, or scenarios discussed, not just generic labels.

## 2. Candidate Profile
State the role and seniority level on the first line in the format:
**Role:** [Job Function] — [Seniority Level]

Then write 2–3 sentences justifying this assessment based on evidence from the transcript (specific examples, tools mentioned, scope of work).

## 3. Candidate Summary
Write a single paragraph of 3–6 sentences covering:
- Background and experience
- Key strengths demonstrated in the interview
- Any notable concerns or gaps
- Overall impression and fit

Rules:
- Be specific and evidence-based. Reference actual things said in the transcript.
- Do not pad or repeat information across sections.
- If the transcript is short or vague on a topic, note that limitation rather than fabricating.
- Maintain a professional but direct tone."""

USER_PROMPT_TEMPLATE = """Please analyze the following interview transcript and produce the structured summary.

<transcript>
{transcript}
</transcript>"""


def summarize_transcript(filepath: str) -> str:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Transcript file not found: {filepath}")

    with open(filepath, "r", encoding="utf-8") as f:
        transcript = f.read().strip()

    if not transcript:
        raise ValueError("Transcript file is empty.")

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "GEMINI_API_KEY environment variable is not set.\n"
            "Set it with: export GEMINI_API_KEY=your_key_here"
        )

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel(
        model_name="gemini-2.0-flash",
        system_instruction=SYSTEM_PROMPT,
    )

    print(f"Analyzing transcript: {filepath}\n{'='*60}\n")

    response = model.generate_content(
        USER_PROMPT_TEMPLATE.format(transcript=transcript)
    )

    return response.text


def main():
    if len(sys.argv) != 2:
        print("Usage: python summarizer.py <transcript_file>")
        print("Example: python summarizer.py sample_transcript_assignment_1.txt")
        sys.exit(1)

    filepath = sys.argv[1]

    try:
        summary = summarize_transcript(filepath)
        print(summary)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except EnvironmentError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
