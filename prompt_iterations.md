# Prompt Iterations Log

## Overview
Tested across both transcripts:
- **Transcript 1**: Prasanna Kumar — frontend/mobile developer (~9 years experience, Angular/React/Ionic)
- **Transcript 2**: Krishna — operations/program manager (ed-tech background, fraud detection, BPO)

---

## Iteration 1

### The Prompt

**System:**
```
You are a recruiter. Summarize this interview transcript into three parts: topics covered, candidate profile, and a candidate summary paragraph.
```

**User:**
```
Transcript:
{full transcript}
```

### Input (excerpt from Transcript 2)
```
[5:01] Candidate: Then promoted into a new department — FDPU, fraud detection and prevention unit...
[6:01] Candidate: Sales team did fraudulent activities... We built FTP risk score, implemented in CRM...
[8:54] Candidate: I convinced leadership to move to a CRM, Merito...
```

### Output
```
Topics Covered: fraud detection, CRM, operations

Candidate Profile: Operations manager with experience in ed-tech.

Candidate Summary: The candidate has experience in operations and fraud detection. They worked with a CRM system. They seem competent but communication needs improvement.
```

### What Worked / What Didn't
The structure was technically there but the outputs were shallow and generic — "fraud detection" and "operations" tell you nothing useful. The profile lacked a seniority assessment and gave no justification. The summary's final point about communication was fabricated (I hadn't told the model to look for concerns). The model ignored most of the transcript content because the prompt gave no guidance on what to extract or how specific to be. Needed to add much more structure and explicit instructions on depth and evidence.

---

## Iteration 2

### The Prompt

**System:**
```
You are an expert technical recruiter. Analyze this interview transcript and produce a structured summary with three sections:

1. Topics Covered — list 4–8 specific themes discussed (name actual tools, skills, scenarios)
2. Candidate Profile — state the role and seniority level, then justify in 2 sentences using evidence from the transcript
3. Candidate Summary — a 3–6 sentence paragraph covering background, strengths, concerns, and overall impression

Be specific. Reference actual things from the transcript. Do not fabricate information.
```

**User:**
```
Here is the interview transcript to analyze:

{full transcript}
```

### Input (excerpt from Transcript 1)
```
[13:06] Candidate: My core technical expertise is on Angular, React and Ionic framework...
[24:57] Candidate: Service layer: "create an Angular service with the CRUD operations using HTTP client and retry and error handling"...
[55:05] Candidate: Zustand, I cannot use this. I worked on React Query.
```

### Output
```
## Topics Covered
- AI-assisted coding with Cursor, GitHub Copilot, Claude
- Ionic v7 mobile development and Capacitor plugins
- Tailwind CSS and responsive design systems
- Angular modular architecture and state management
- React state management (Context API, React Query)
- Camera capture and file system syncing with Capacitor
- Code snippet writing under interview pressure

## Candidate Profile
**Role:** Frontend/Mobile Engineer — Mid-Senior Level

The candidate has 9+ years of experience across Angular, React, and Ionic. They demonstrated broad practical knowledge across the stack but showed a gap when asked about Zustand (unfamiliar) and struggled to write clean code snippets live, suggesting stronger architectural thinking than hands-on coding fluency.

## Candidate Summary
Prasanna Kumar is a frontend engineer with nine years of experience specializing in Angular, React, and Ionic for hybrid mobile applications. He demonstrated solid architectural thinking — describing modular structures, lazy loading, RxJS state patterns, and Capacitor plugin workflows clearly. His strength is in system design and tooling decisions. However, he struggled with live coding tasks: he couldn't write a Zustand store (unfamiliar with it) and the Redux slice code was incomplete and required prompting. Communication was functional but verbose, with some imprecision when explaining code. Overall a competent mid-senior engineer, better suited to design-led roles than highly hands-on coding interviews.
```

### What Worked / What Didn't
This was a significant improvement. The topics were specific and useful, and the profile had a justified seniority assessment. The summary was evidence-based and surfaced a genuine concern (Zustand gap, live coding weakness). However, I noticed two issues: (1) the section headers weren't consistent — sometimes the model used `##`, sometimes bold, depending on the run; (2) on Transcript 2 (Krishna), the profile said "Program Manager — Mid Level" without enough justification and the summary under-emphasized his most impressive contribution (the fraud detection scoring system). The prompt needed to push harder on format consistency and on surfacing the candidate's most notable achievement specifically.

---

## Iteration 3 — Final

### The Prompt

**System:**
```
You are an expert technical recruiter and talent analyst. Your task is to analyze interview transcripts and produce structured candidate summaries.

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
- Maintain a professional but direct tone.
```

**User:**
```
Please analyze the following interview transcript and produce the structured summary.

<transcript>
{full transcript}
</transcript>
```

### Input
Both full transcripts were tested.

### Output for Transcript 1 (Prasanna Kumar)
```
## 1. Topics Covered
- AI-assisted development using Cursor, GitHub Copilot, and Claude in daily workflows
- Ionic v7 + Angular hybrid mobile app architecture and performance optimization
- Capacitor plugins: camera capture, file system storage, and network-aware backend sync
- Tailwind CSS utility-first approach, responsive design systems, and global theming
- Angular modular architecture: core/shared/feature separation, lazy loading, HTTP interceptors
- React state management: Context API, React Query for server state, Redux slices
- Live coding: Capacitor image capture snippet, Redux slice structure (TypeScript)
- Handling knowledge gaps under pressure (Zustand unfamiliar; Redux slice incomplete)

## 2. Candidate Profile
**Role:** Frontend / Mobile Engineer — Mid-Senior Level

Prasanna has 9+ years building Angular, React, and Ionic applications with real deployment to iOS and Android. He spoke fluently about architectural decisions — lazy loading, RxJS BehaviorSubject, modular folder structures — but his live coding was halting and incomplete, pointing to stronger design intuition than execution speed under pressure.

## 3. Candidate Summary
Prasanna Kumar is a frontend and mobile engineer with nine years of experience across Angular, React, and Ionic, with recent exposure to AI-assisted coding tools including Cursor and Claude. His clearest strength is system-level thinking: he structured coherent answers on modular architecture, Capacitor plugin workflows, and state management strategy without prompting. The main concern is hands-on fluency under pressure — he was unfamiliar with Zustand and could not complete the Redux slice code without significant guidance, and his verbal explanations were sometimes imprecise. He is a solid candidate for roles that emphasize design, architecture, and cross-platform mobile experience, but may need support in fast-paced, code-first environments.
```

### Output for Transcript 2 (Krishna)
```
## 1. Topics Covered
- End-to-end fraud detection system design: credit scoring, CRM integration, risk scoring model
- Vendor onboarding, performance management, and contract-based offboarding
- CRM implementation from scratch (Merito), BRD/PRD drafting, and product collaboration
- Stakeholder and leadership communication: weekly/monthly business reviews, executive dashboards
- KPI design for sales teams: talk time, connected calls, revenue targets, incentive alignment
- BPO and calling operations: predictive dialing, auto-dialer, CRM pop-ups
- Conflict resolution: handling stakeholder data disputes and cross-geography prioritization
- Communication gap flagged by interviewer: Hindi jargon usage, confidence in leadership settings

## 2. Candidate Profile
**Role:** Program / Operations Manager — Mid Level

Krishna has led complex, cross-functional initiatives — most notably building a fraud detection scoring system that integrated Experian, CIBIL, Truecaller, Jio, and RBL Bank, reducing audit volume by 90%. He has drafted BRDs, managed pan-India vendor networks, and presented to CXO-level stakeholders, indicating genuine mid-level program management scope rather than coordinator-level work.

## 3. Candidate Summary
Krishna is an operations and program manager with approximately six years of experience in ed-tech, with hands-on exposure to fraud detection, CRM implementation, vendor management, and business analytics. His standout contribution is designing a proprietary risk scoring model from scratch that integrated multiple external data sources and reduced fraudulent orders significantly — a project requiring both technical coordination and executive persuasion. He is methodical in vendor management and demonstrates sound judgment in stakeholder prioritization. The primary concern flagged by the interviewer is communication — he defaults to Hindi jargon under pressure and may struggle to project confidence in senior leadership or international settings. Overall a capable and resourceful operator, best suited to roles with structured stakeholder environments while he continues to develop executive communication polish.
```

### What Worked / What Didn't
The XML-wrapped transcript input (`<transcript>...</transcript>`) eliminated formatting ambiguity. Explicit format rules ("EXACTLY the following three sections") made the headers consistent across both runs. The "Rules" block at the end — especially "reference actual things said" and "note limitations rather than fabricating" — improved specificity significantly. The final outputs surfaced the right strengths (risk scoring system for Krishna, architectural thinking for Prasanna) and honest concerns. One remaining limitation: the model naturally synthesizes across the transcript but cannot catch things like tone of voice or hesitation patterns visible only in a live setting.
