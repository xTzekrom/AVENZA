# AVENZA

**"Everything You Need to Learn, Teach & Grow."**

AVENZA is a mobile-first, multi-tenant Education Technology SaaS ecosystem designed for students, independent teachers, tutors, coaching centres, and educational institutes.

## Five-File Project Structure

```text
AVENZA/
├── main.py
├── ai_engine.py
├── index.html
├── requirements.txt
└── README.md
```

- `main.py` — Flask application (`app`), routes (`/`, `/health`, `/api/v1/status`, `/api/v1/meta/demo-config`, `/api/v1/ai/health`), environment-based configuration, and centralized error handlers.
- `ai_engine.py` — Modular AI integration placeholders for future Google Gemini integration (`GeminiProviderClient`, `parse_json_payload`, `validate_questions`, `generate_test`, `generate_quiz`, `generate_explanation`, `solve_doubt`, `generate_study_plan`, `analyze_performance`, `generate_pyq_practice`).
- `index.html` — Complete HTML5, CSS3, and Vanilla JavaScript frontend containing the landing page, Student dashboard, Educator & Institute ERP dashboard, AI workspace interface, and demo auth/onboarding flows.
- `requirements.txt` — Minimal Python dependencies (`Flask==3.1.0`).
- `README.md` — Beginner-friendly setup guide, demo boundaries, and architecture notes.

## Current Status (Phase 9 — Quality Assurance)

- Completed Phase 9: Audited all five project files (`main.py`, `ai_engine.py`, `index.html`, `requirements.txt`, `README.md`), verified Python syntax via AST, checked HTML/CSS/JS tag balance and security boundaries, and kept `pendingFeesDemo` synchronized with recorded demo fee entries.
- Note: Live runtime HTTP/JS execution was not run in this sandbox because `flask` and a headless browser are not installed here; all claims are grounded in static inspection and AST checks.

### Previous Milestone (Phase 8)

- Completed Phase 8: Finalized `requirements.txt` with minimal dependencies and expanded `README.md` with clear Android setup instructions, demo limitations, security notes, and future database, authentication, Gemini AI, and modularization roadmaps.

### Previous Milestones (Phases 1–7)

- **Phase 1:** Initialized the exact five-file project structure under `AVENZA/`.
- **Phase 2:** Built the design system (`#101B35`, `#2563EB`, `#3B82F6`, `#06B6D4`, `#F7F9FC`, `#182230`, `#718096`), inline SVG logo, responsive layouts (320px to 1440px+), and landing page sections.
- **Phase 3:** Built the Student workspace (Home, Explore, My Learning, interactive Mock Test engine with timer/palette/scoring/review, Quiz engine, Digital Library with sorting/bookmarks, AI Workspace UI shell, and Profile with `localStorage`).
- **Phase 4:** Built the Educator & Institute ERP workspace (multi-tenant workspace switching, Overview, Batch CRUD, Course publishing, Student directory, Live class scheduling placeholders, Tests/Assignments, Study Materials, interactive Attendance register, Demo Fee ledger & receipt preview, Enquiries, Analytics, Staff, and Institute Settings).
- **Phase 5:** Added the Auth / Role Selection & Onboarding modal (`STUDENT` vs. `TEACHER / EDUCATOR / INSTITUTE` paths, login/register/forgot-password demo flows without storing passwords in `localStorage`) and global demo reset.
- **Phase 6:** Expanded `main.py` with status/health/demo-config endpoints and error handlers, and added a non-blocking backend config check in `index.html`.
- **Phase 7:** Expanded `ai_engine.py` with environment-based configuration (`GEMINI_API_KEY`, `GEMINI_MODEL`), schema validation, error classes, and structured placeholder interfaces.

## Beginner-Friendly Setup on Android (Pydroid 3 / Termux)

1. Keep all five files together inside a folder named `AVENZA/`.
2. In your Python environment (such as Pydroid 3 or Termux), install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Flask server:
   ```bash
   python main.py
   ```
4. Open `http://127.0.0.1:5000` in your mobile browser. (You can also open `index.html` directly for offline static UI previewing, though Flask routes require `python main.py`.)

## Demo Functionality & Current Limitations

- **Static Serving Disabled & Production Key Guard:** `main.py` sets `static_folder=None` so project source files (`main.py`, `ai_engine.py`, `README.md`, `requirements.txt`) are not served as static assets, and raises a `RuntimeError` if `AVENZA_SECRET_KEY` is missing when `AVENZA_ENV=production`.

- **Demo Mode Only:** All student/educator records, mock tests, attendance marks, and fee ledgers use sample/local demo data (`localStorage`), with no real accounts, real-time video streaming, or live payment processing.
- **No Passwords Stored in `localStorage`:** Demo authentication UI does not persist passwords in `localStorage` and does not claim production authentication.
- **No Exposed Secrets:** Frontend code does not expose API keys.

## Future Roadmap & Integrations

- **Database & Multi-Tenancy:** Replace browser `localStorage` state with a server-side database and strict tenant-level data isolation across institutes and independent educators.
- **Authentication & Security:** Implement server-side session authentication, role-based access control (RBAC), CSRF protection, input validation, rate limiting, and audit logs.
- **Google Gemini Integration:** Wire `GeminiProviderClient` in `ai_engine.py` to live Google Gemini calls using `GEMINI_API_KEY` and an appropriate available model configured via environment variables, while keeping structured JSON validation and error/rate-limit handling.
- **Future Modularization (~20–30 Files):** Split routes, auth/RBAC, multi-tenant models, assessment services, billing/ledger modules, AI handlers, and UI components into dedicated files once the core workflow stabilizes.
