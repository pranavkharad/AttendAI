# AttendAI – AI-Powered Attendance Management System

**Developed by Pranav Kharad**

AttendAI is a Streamlit-based attendance management application with face-recognition and voice-recognition workflows. It provides separate teacher and student portals, subject management, QR-code quick enrollment, and attendance history backed by Supabase.

- **GitHub Repository:** https://github.com/pranavkharad/AttendAI
- **Live URL:** https://attendai-pranav-kharad.streamlit.app/ *(build running on Python 3.12; requires `SUPABASE_URL` and `SUPABASE_KEY` configured in Streamlit Secrets and Supabase schema/RLS setup to load the portals)*

## Features

- Teacher registration and login (bcrypt password hashing)
- Student FaceID login and profile registration
- Optional voice-profile enrollment for students
- Subject creation, listing, and QR-code/link sharing (`?join-code=...`)
- Student enrollment and unenrollment per subject
- Classroom attendance via multi-photo face recognition (dlib + SVM)
- Classroom attendance via bulk audio voice recognition (librosa + Resemblyzer)
- Teacher attendance history summaries and student attendance stats
- Supabase-backed data storage

## Technology Stack

- **Language & Runtime:** Python 3.12
- **Web UI:** Streamlit (`>=1.53.0`)
- **Data:** NumPy (`<2.0.0`), pandas (`>=2.2.0,<3.0.0`)
- **Face Recognition:** `dlib-bin`, `face_recognition_models`, `scikit-learn`
- **Voice Recognition:** `torch` (CPU wheel on Linux, `<2.6.0`), `librosa` (`>=0.10.2,<0.11.0`), `resemblyzer`
- **Database:** Supabase (`supabase`)
- **Auth & Utilities:** `bcrypt`, `segno`, `Pillow`

## Project Structure

```text
.
├── app.py
├── packages.txt
├── requirements.txt
├── supabase_schema.sql
├── .gitignore
├── README.md
└── src/
    ├── components/
    ├── database/
    ├── pipelines/
    ├── screens/
    └── ui/
```

## Installation & Local Setup

1. Ensure **Python 3.12** is installed (recommended for compatibility with `librosa`, `resemblyzer`, and `dlib-bin`).
2. On Linux, install OS dependencies listed in `packages.txt`:
   ```bash
   sudo apt-get update && sudo apt-get install -y build-essential libsndfile1 ffmpeg
   ```
3. Create and activate a virtual environment:
   ```bash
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
   SUPABASE_KEY = "your_supabase_anon_or_publishable_key"
   ```
   You can also supply `SUPABASE_URL` and `SUPABASE_KEY` as environment variables.
6. Run the application:
   ```bash
   streamlit run app.py
   ```

## Supabase Setup

1. Create a dedicated Supabase project.
2. Review [`supabase_schema.sql`](supabase_schema.sql) and run the non-destructive table definitions in the Supabase SQL Editor if the required tables (`teachers`, `students`, `subjects`, `subject_students`, `attendance_logs`) do not already exist.
3. Configure Row Level Security (RLS) policies appropriate for your deployment. Never use a `service_role` or `sb_secret_` key in Streamlit secrets or client-facing deployments.
4. Set `SUPABASE_URL` and `SUPABASE_KEY` (publishable/anon key) in `.streamlit/secrets.toml` or Streamlit Community Cloud Secrets.

## Deployment on Streamlit Community Cloud

1. Push safe source code to `https://github.com/pranavkharad/AttendAI` (`main` branch).
2. Open https://share.streamlit.io/ and create a new app:
   - **Repository:** `pranavkharad/AttendAI`
   - **Branch:** `main`
   - **Main file path:** `app.py`
   - **App URL:** `attendai-pranav-kharad`
   - **Python version (Advanced settings):** `3.12`
3. In **App Settings → Secrets**, add:
   ```toml
   SUPABASE_URL = "your_supabase_project_url"
   SUPABASE_KEY = "your_supabase_anon_or_publishable_key"
   ```
4. Deploy and monitor the build logs.

## Security & Privacy

- Never commit `.streamlit/secrets.toml`, `.env`, API keys, passwords, database exports, student photos, voice recordings, or biometric embeddings.
- The app detects and refuses to start with a `service_role` / `sb_secret_` key in `SUPABASE_KEY`.
- Obtain informed consent before collecting real face or voice biometric data. Use synthetic data for demos and testing.

## Known Limitations

- The application uses custom `teachers` table password login (with bcrypt) and biometric student lookup over the Supabase anon/publishable key rather than Supabase Auth JWT sessions. For production use with real student data, migrate to Supabase Auth with strict `auth.uid()`-scoped RLS policies.
- `resemblyzer` and `webrtcvad` require `build-essential` and `libsndfile1` on Linux, and PyTorch/Resemblyzer model loading adds memory overhead on Streamlit Community Cloud free-tier instances.
- End-to-end live verification requires active Supabase credentials and schema/RLS setup.

## Developer

**Pranav Kharad**
