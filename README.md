<div align="center">

  # 🔍 LandingLens AI — Intelligent Ad-to-Conversion Analytics Platform

  **Evidence-Grounded Analysis · Ad-to-Page Alignment · Conversion Optimization**

  [![Next.js](https://img.shields.io/badge/Next.js-14-000000?logo=next.js&logoColor=white)](https://nextjs.org/)
  [![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
  [![Python](https://img.shields.io/badge/Python-3.11-3776ab?logo=python&logoColor=white)](https://python.org)
  [![Playwright](https://img.shields.io/badge/Playwright-Web_Scraping-2EAD33?logo=playwright&logoColor=white)](https://playwright.dev/)
  [![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

  <br />

  *Transforms raw ad copy and landing page URLs into actionable conversion intelligence — measuring message match, detecting unverified claims, and generating evidence-grounded optimization experiments.*

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Platform Screenshots](#-platform-screenshots)
- [System Architecture](#-system-architecture)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Quick Start](#-quick-start)
- [Evidence Grounding Engine](#-evidence-grounding-engine)

---

## 🎯 Overview

**LandingLens AI** is an advanced analytics platform that bridges the gap between top-of-funnel advertising and on-page conversion. By scraping live landing pages and analyzing them alongside their corresponding ad creatives using Large Language Models (LLMs), it generates deep, evidence-grounded insights into:

- **Message Match** (Is the ad's promise fulfilled on the page?)
- **Offer Verification** (Are discounts and freebies actually present?)
- **Conversion Friction** (Where are users dropping off and why?)
- **Optimization Opportunities** (What should we A/B test next?)

The platform rigorously enforces **cross-field consistency**, ensuring that unverified commercial claims (e.g., a 40% discount missing from the landing page) are flagged and safely handled without hallucinations.

> **North Star Metric:** Ad-to-Page Continuity — ensuring users experience zero friction from the click to the conversion.

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🤖 **AI-Powered Analysis** | Leverages Gemini/OpenAI to analyze ad copy, screenshots, and live page content. |
| 📊 **Conversion Scorecard** | Multi-axis radar scoring across Match, Trust, Offer, CTA Consistency, and more. |
| 🛡️ **Evidence Grounding** | Strict LLM validation ensuring recommendations are backed by scraped page data. |
| 🕸️ **Advanced Scraping** | Playwright & HTTPX pipeline with SPA detection to capture dynamic page context. |
| 🎯 **Prioritized Opportunities** | Exactly 5 top-ranked, high-impact opportunities for immediate implementation. |
| 🔄 **Before/After Visualization** | Clear side-by-side comparisons of current vs. recommended page copy. |
| 🧪 **Experiment Engine** | Generates concrete hypotheses, variations, and expected lift metrics for A/B testing. |
| 🛠️ **Auto-Repair Validation** | Self-healing LLM pipeline that automatically detects and fixes invalid JSON outputs. |

---

## 📸 Platform Screenshots

### 1. Landing Page & Analysis Form
The entry point to the platform. Users input their ad campaign details, target URL, and optional screenshots to kick off the AI analysis pipeline.

<table>
  <tr>
    <td align="center"><strong>Landing Page</strong></td>
    <td align="center"><strong>Analysis Setup Form</strong></td>
  </tr>
  <tr>
    <td><img src="app/public/landing page.png" width="100%" alt="Landing Page" /></td>
    <td><img src="app/public/analysisform.png" width="100%" alt="Analysis Form" /></td>
  </tr>
</table>

---

### 2. Analysis Dashboard & Recommendations
The comprehensive analysis dashboard featuring the Conversion Scorecard (Multi-axis Radar Chart), Executive Summary, and detailed Recommendations.

<table>
  <tr>
    <td align="center"><strong>Analysis Dashboard</strong></td>
    <td align="center"><strong>Recommendations</strong></td>
  </tr>
  <tr>
    <td><img src="app/public/Analysis page.png" width="100%" alt="Analysis Dashboard" /></td>
    <td><img src="app/public/recomandation page.png" width="100%" alt="Recommendations Page" /></td>
  </tr>
</table>

---

### 3. Execution Strategy: Opportunities & Before/After
Actionable outputs ready for the marketing and engineering teams, including the strict Top 5 Opportunities matrix and Before/After copy adjustments.

<table>
  <tr>
    <td align="center"><strong>Top 5 Opportunities</strong></td>
    <td align="center"><strong>Before/After Comparisons</strong></td>
  </tr>
  <tr>
    <td><img src="app/public/top5 oppotunity.png" width="100%" alt="Top 5 Opportunities" /></td>
    <td><img src="app/public/before-after page.png" width="100%" alt="Before/After Page" /></td>
  </tr>
</table>

---

## 🏗️ System Architecture

### Data Flow

```text
User Input (Ad Copy, URL, Screenshot) 
        │
        ▼
   FastAPI Backend ──▶ HTTPX / Playwright Scraper (Extracts H1, CTAs, Body)
        │
        ▼
   LLM Prompt Orchestration (System Invariants + Scraping Context)
        │
        ▼
   LLM Provider (Gemini / OpenAI)
        │
        ▼
   Pydantic Validation & Auto-Repair Engine (Cross-Field Consistency Checks)
        │
        ▼
   Next.js Frontend ──▶ Scorecards, Matrices, and Actionable Experiments
```

---

## 💻 Tech Stack

### Frontend
| Technology | Purpose |
|-----------|---------|
| **Next.js 14** | React framework for SSR and optimal performance |
| **Tailwind CSS** | Utility-first styling for the beautiful dark-mode UI |
| **Recharts** | Rendering the dynamic Multi-axis Radar Conversion Scorecard |
| **React Hook Form** | Handling complex analysis inputs |

### Backend
| Technology | Purpose |
|-----------|---------|
| **Python 3.11** | Core application language |
| **FastAPI** | Async REST API framework |
| **Playwright & HTTPX** | Robust web scraping with JS rendering support |
| **Pydantic v2** | Strict LLM output validation and schema enforcement |
| **Pytest** | Comprehensive test suite ensuring AI output reliability |

---

## 📁 Project Structure

```text
LandingLens-Ai/
│
├── 📁 app/                          # Next.js Frontend
│   ├── app/                         # App Router (Pages & Layouts)
│   ├── components/                  # UI Components (Scorecard, Radar Chart, etc.)
│   ├── lib/                         # API clients & utilities
│   └── public/                      # Static assets & screenshots
│
├── 📁 backend/                      # FastAPI Backend
│   ├── app/
│   │   ├── api/                     # REST Endpoints
│   │   ├── prompts/                 # LLM System, Analysis, and Repair Prompts
│   │   ├── providers/               # LLM Provider integrations (Gemini, OpenAI)
│   │   ├── schemas/                 # Pydantic validation models
│   │   └── services/                # Scraper and Business Logic
│   └── tests/                       # 100+ Pytest suite (Validation & Grounding)
│
└── README.md                        # Project documentation
```

---

## 🚀 Quick Start

### Prerequisites
- Node.js 18+
- Python 3.11+

### 1. Start the Backend

```bash
cd backend
python -m venv venv
source venv/Scripts/activate  # Or venv/bin/activate on Mac/Linux
pip install -r requirements.txt
playwright install

# Create a .env file and add your GEMINI_API_KEY / OPENAI_API_KEY
cp .env.example .env

# Run the FastAPI server
uvicorn app.main:app --reload
```

### 2. Start the Frontend

```bash
cd app
npm install
npm run dev
```

Navigate to **[http://localhost:3000](http://localhost:3000)** to view the platform.

---

## 🛡️ Evidence Grounding Engine

One of LandingLens AI's core innovations is its **Evidence Grounding Engine**. LLMs frequently hallucinate when analyzing marketing copy, often recommending the addition of unverified discounts or phantom promotions.

Our architecture enforces a **Global Cross-Field Invariant**:
1. If an ad claims "Save 40%", but the scraper finds no evidence of it on the landing page, the claim is classified as **Unverified**.
2. The system prompt globally enforces that unverified claims **cannot leak** into Recommendations, Call-to-Action examples, or Experiment variations as factual statements.
3. It forces the LLM to output "Verification-First" logic (e.g., *"If the 40% discount is verified, update the CTA..."*).
4. If the LLM violates this invariant, Pydantic validation catches structural anomalies and triggers a self-healing `repair_prompt` loop to correct the payload before it ever reaches the user.

---

<div align="center">
  <br />
  <sub>Intelligent Ad-to-Conversion Analytics · AI-Powered Marketing · Full-stack Engineering</sub>
  <br /><br />
</div>
