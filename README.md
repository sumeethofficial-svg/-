# Interview Transcript Summarizer

A command-line tool that takes an interview transcript and produces a structured summary: topics covered, candidate profile with seniority justification, and a concise candidate paragraph.

---

## How to Run

### 1. Install dependencies

```bash
pip install google-generativeai
```

### 2. Set your API key

Get a free key at **https://aistudio.google.com** → Get API key.

```bash
export GEMINI_API_KEY=your_key_here
```

Or create a `.env` file (do **not** commit this):
```
GEMINI_API_KEY=your_key_here
```

And load it before running:
```bash
source .env  # if you export it inside the file
# or use python-dotenv if you prefer
```

### 3. Run the script

```bash
python summarizer.py sample_transcript_assignment_1.txt
python summarizer.py sample_transcript_assignment_2.txt
```

Output prints directly to the terminal. To save to a file:
```bash
python summarizer.py sample_transcript_assignment_1.txt > summary_1.txt
```

---

## Provider and Model

- **Provider:** Google AI Studio (Gemini)
- **Model:** `gemini-2.0-flash`

Free tier — ~1,500 requests/day, no credit card required. Chosen for generous limits, large context window (1M tokens), and strong instruction-following on structured output tasks.

---

## Reflection

**What surprised me:**
The biggest surprise was how much prompt structure affected specificity. Early versions with vague instructions like "summarize into three parts" produced outputs that were technically correct but useless — generic labels like "operations" instead of "fraud detection risk scoring using Experian, CIBIL, and Truecaller." The shift came from adding explicit guidance to *name actual tools and scenarios*, not just themes. The other surprise was how useful the `<transcript>` XML wrapper was — it eliminated edge cases where the model got confused about where the instruction ended and the transcript began.

**What I'd improve with another day:**
- Add a `--output` flag to write results to a file with a structured name
- Test against 5–10 more transcripts to identify where the prompt breaks (very short transcripts, non-English content, transcripts where the interviewer dominates)
- Experiment with a two-step approach: first extract a bullet list of raw facts, then synthesize — this might reduce hallucination risk on ambiguous transcripts
- Add a confidence/uncertainty flag: if the transcript is under ~500 words, warn the user the summary may be thin

**Limitations of the final prompt:**
- The model cannot detect paralinguistic signals (hesitation, nervousness, tone) — it only has text, so concerns like "struggled under pressure" are inferred from content gaps, not delivery
- Seniority assessment is approximate — the model infers from scope of work described, but candidates may understate or overstate experience
- The prompt assumes English transcripts with reasonably clear speaker labels (`Interviewer:` / `Candidate:`); unconventional formats may degrade output
- With very short or vague transcripts, the "Topics Covered" section may pad with inferred rather than evidenced themes

---

## Files

```
summarizer.py          # Main script
prompt_iterations.md   # Three prompt versions with analysis
README.md              # This file
.gitignore             # Includes .env
```

## .gitignore

```
.env
__pycache__/
*.pyc
```
