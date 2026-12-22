# AttendAI – AI-Powered Attendance Management System

**Developed by Pranav Kharad**

AttendAI is a Streamlit-based attendance management application with face-recognition and voice-recognition workflows. It includes separate teacher and student experiences, subject enrollment, and attendance records.

## Features

- Teacher registration and login
- Student registration and login flow
- Subject creation and student enrollment
- Attendance workflows using face and voice recognition
- Attendance history and teacher-facing summaries
- Supabase-backed data storage

## Technology

- Python
- Streamlit
- NumPy and pandas
- face_recognition / dlib-based face processing
- librosa and resemblyzer for voice processing
- Supabase
- bcrypt
- Pillow and segno

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Configure Streamlit secrets in `.streamlit/secrets.toml`:

   ```toml
   SUPABASE_URL = "your_supabase_project_url"
   SUPABASE_KEY = "your_supabase_anon_or_publishable_key"
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

## Configuration and security

- Never commit `.streamlit/secrets.toml`, API keys, passwords, database exports, student photos, voice recordings, or biometric embeddings.
- Use a dedicated Supabase project and review its Row Level Security (RLS) policies before connecting real users.
- The app processes face and voice data. Obtain informed consent and follow applicable privacy and data-protection requirements. Use synthetic test data for demos.
- The supplied source expects Supabase tables and columns to exist. The database schema and policies were not included in the supplied archive, so configure those separately before expecting the app to run.

## Project structure

```text
.
├── app.py
├── requirements.txt
└── src/
    ├── components/
    ├── database/
    ├── pipelines/
    ├── screens/
    └── ui/
```

## Project status

The application still requires dependency installation, Supabase schema and policy configuration, and end-to-end testing before it can be described as a fully working live deployment.

## Developer

**Pranav Kharad**
