# AttendAI – AI-Powered Attendance Management System

**Developed by Pranav Kharad**

AttendAI is a full-stack Streamlit attendance management web application that combines **face recognition** (`dlib` + SVM) and **voice recognition** (`librosa` + `Resemblyzer`) with dedicated **Teacher** and **Student** portals, QR-code subject enrollment, and **Supabase** cloud persistence.

- **GitHub Repository:** https://github.com/pranavkharad/AttendAI
- **Live Demo:** https://attendai-pranav-kharad.streamlit.app/
- **License:** [MIT License](LICENSE)

---

## Problem Statement

Manual attendance tracking in classrooms is time-consuming, prone to human error, and vulnerable to proxy attendance. Maintaining consistent digital records across multiple subjects and sections also adds administrative overhead for teachers while giving students limited visibility into their own attendance history.

## Objectives

- Automate classroom attendance marking using **multi-photo face recognition** and **bulk voice recognition**.
- Provide separate, easy-to-use **Teacher** and **Student** portals in a single web interface.
- Simplify course onboarding using shareable **QR codes and join links**.
- Persist teachers, students, subjects, enrollments, and attendance logs reliably in **Supabase**.
- Enforce safe secret management (no hardcoded credentials; blocks `service_role` / `sb_secret_` keys).

## Screenshots

![AttendAI Home Page](assets/home.png)
*Live deployment of AttendAI on Streamlit Community Cloud (`Python 3.12`).*

## Features

- **Teacher Portal:** Registration and login (`bcrypt` password hashing), subject creation, QR-code/link sharing (`?join-code=...`), multi-photo face analysis attendance, bulk audio voice attendance, and summarized attendance history.
- **Student Portal:** FaceID login and registration, optional voice-profile enrollment, subject enrollment by code or QR link, unenrollment, and per-subject attendance statistics.
- **QR Quick Enrollment:** Generates scannable QR codes linking directly to `/?join-code=<SUBJECT_CODE>`.
- **Biometric Pipelines:** 128-D face embeddings via `dlib` + `face_recognition_models` with an SVM classifier, plus speaker verification embeddings via `librosa` + `Resemblyzer`.
- **Cloud-Ready Configuration:** Reads `SUPABASE_URL` and `SUPABASE_KEY` from Streamlit Secrets (or environment variables) and surfaces clear setup errors instead of raw tracebacks.

## Architecture

```mermaid
flowchart LR
    U[Teacher / Student Browser] --> S[Streamlit App - app.py]
    S --> TS[Teacher Portal]
    S --> SS[Student Portal]
    TS --> FP[Face Pipeline: dlib + SVM]
    TS --> VP[Voice Pipeline: librosa + Resemblyzer]
    SS --> FP
    SS --> VP
    TS --> QR[QR Generator: segno]
    TS --> DB[Supabase Client - config.py / db.py]
    SS --> DB
    DB --> PG[(Supabase PostgreSQL)]
```

## Technology Stack

- **Language & Runtime:** Python 3.12
- **Web Framework:** Streamlit (`>=1.53.0`)
- **Data Processing:** NumPy (`<2.0.0`), pandas (`>=2.2.0,<3.0.0`), PyArrow (`<26`)
- **Face Recognition / ML:** `dlib-bin`, `face_recognition_models`, `scikit-learn`
- **Voice Recognition:** PyTorch (CPU wheel on Linux, `<2.6.0`), `librosa` (`>=0.10.2,<0.11.0`), `resemblyzer`, `webrtcvad`
- **Database & Auth:** Supabase (`supabase`), `bcrypt`
- **QR & Media Utilities:** `segno`, `Pillow`
- **Deployment:** Streamlit Community Cloud (`packages.txt` + `requirements.txt`)

## Project Structure

```text
.
├── app.py                        # Main Streamlit entry point & routing
├── assets/
│   └── home.png                  # Live app screenshot
├── packages.txt                  # Linux OS packages for Streamlit Cloud
├── requirements.txt              # Tested Python 3.12 dependencies
├── supabase_schema.sql           # Non-destructive schema & RLS reference
├── LICENSE                       # MIT License
├── .gitignore
├── README.md
└── src/
    ├── components/               # Reusable header, footer, cards & dialogs
    ├── database/                 # Supabase client guard & CRUD helpers
    ├── pipelines/                # Face & voice recognition pipelines
    ├── screens/                  # Home, Teacher, and Student screens
    └── ui/                       # Custom Streamlit CSS/layout helpers
```

## Installation & Local Setup

1. Ensure **Python 3.12** is installed.
2. On Linux, install system dependencies listed in `packages.txt`:
   ```bash
   sudo apt-get update && sudo apt-get install -y build-essential libsndfile1 ffmpeg
   ```
3. Clone the repository and create a virtual environment:
   ```bash
   git clone https://github.com/pranavkharad/AttendAI.git
   cd AttendAI
   python3.12 -m venv .venv
   source .venv/bin/activate
   ```
4. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Create `.streamlit/secrets.toml` locally (never commit this file):
   ```toml
   SUPABASE_URL = "your_supabase_project_url"
   SUPABASE_KEY = "your_supabase_publishable_or_anon_key"
   ```
   *(Environment variables `SUPABASE_URL` and `SUPABASE_KEY` are also supported.)*
6. Start the application:
   ```bash
   streamlit run app.py
   ```

## Supabase Setup

1. Create a Supabase project.
2. Review [`supabase_schema.sql`](supabase_schema.sql) and execute the table definitions (`teachers`, `students`, `subjects`, `subject_students`, `attendance_logs`) in the Supabase SQL Editor if they do not already exist.
3. Configure Row Level Security (RLS) policies appropriate for your environment. **Never** use a `service_role` or `sb_secret_` key in Streamlit Secrets.

## Deployment on Streamlit Community Cloud

1. Open https://share.streamlit.io/ and select:
   - **Repository:** `pranavkharad/AttendAI`
   - **Branch:** `main`
   - **Main file path:** `app.py`
   - **Python version (Advanced settings):** `3.12`
2. Add `SUPABASE_URL` and `SUPABASE_KEY` (publishable/anon key) under **App Settings → Secrets**.
3. Deploy and check **Manage app** logs to verify startup.

## Security & Privacy

- Never commit `.streamlit/secrets.toml`, `.env`, API keys, passwords, database exports, student photos, voice recordings, or biometric embeddings.
- [`src/database/config.py`](src/database/config.py) blocks startup if `SUPABASE_URL` / `SUPABASE_KEY` are missing, placeholders, or appear to be a `service_role` / `sb_secret_` key.
- Obtain informed consent before collecting real biometric data. Use synthetic test data for demos and evaluation.

## Known Limitations

- The current app uses custom `teachers` password auth (`bcrypt`) and biometric student lookups over the Supabase anon/publishable key instead of Supabase Auth JWT sessions. For production use with real student data, migrate to Supabase Auth with strict `auth.uid()`-scoped RLS policies.
- End-to-end live database testing on Streamlit Cloud requires a valid `SUPABASE_KEY` matching the project URL in Streamlit Secrets.
- PyTorch/Resemblyzer model loading increases memory usage on free-tier cloud containers.

## Future Improvements

- Migrate authentication to **Supabase Auth** with `auth.uid()`-scoped RLS policies.
- Add CSV/Excel attendance export and date-range analytics dashboards for teachers.
- Add multi-sample face/voice enrollment to improve recognition robustness across lighting and noise conditions.
- Add automated unit and integration tests (CI workflow via GitHub Actions).
- Add dark/light accessibility improvements and mobile-responsive camera guidance.

## License & Attribution

Licensed under the [MIT License](LICENSE) — © 2026 **Pranav Kharad**.
Built with open-source libraries including Streamlit, dlib, `face_recognition_models`, Resemblyzer, librosa, PyTorch, scikit-learn, segno, and Supabase.
