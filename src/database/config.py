import os
import base64
import json
import streamlit as st
from supabase import create_client, Client

_PLACEHOLDER_VALUES = {
    "your_supabase_project_url",
    "your_supabase_anon_or_publishable_key",
    "actual Supabase project URL",
    "actual Supabase publishable/anon key",
}


def _get_config_value(name: str) -> str:
    value = None
    try:
        if name in st.secrets:
            value = st.secrets[name]
    except Exception:
        value = None
    if not value:
        value = os.environ.get(name)
    return str(value).strip() if value is not None else ""


def _is_service_role_key(key: str) -> bool:
    if key.startswith("sb_secret_"):
        return True
    parts = key.split(".")
    if len(parts) == 3:
        try:
            padded = parts[1] + "=" * (-len(parts[1]) % 4)
            payload = json.loads(base64.urlsafe_b64decode(padded).decode("utf-8"))
            if payload.get("role") == "service_role":
                return True
        except Exception:
            pass
    return False


def _create_supabase_client() -> Client:
    supabase_url = _get_config_value("SUPABASE_URL")
    supabase_key = _get_config_value("SUPABASE_KEY")

    missing = []
    if not supabase_url or supabase_url in _PLACEHOLDER_VALUES:
        missing.append("SUPABASE_URL")
    if not supabase_key or supabase_key in _PLACEHOLDER_VALUES:
        missing.append("SUPABASE_KEY")

    if missing:
        st.error(
            "AttendAI configuration error: missing or placeholder Streamlit secret(s): "
            f"{', '.join(missing)}. "
            "Add your Supabase project URL and publishable/anon key in "
            "`.streamlit/secrets.toml` (local) or Streamlit Community Cloud App Settings -> Secrets."
        )
        st.stop()

    if not supabase_url.startswith("https://"):
        st.error("AttendAI configuration error: `SUPABASE_URL` must start with `https://`.")
        st.stop()

    if _is_service_role_key(supabase_key):
        st.error(
            "AttendAI security error: `SUPABASE_KEY` appears to be a Supabase service-role/secret key. "
            "Use the publishable/anon key with Row Level Security (RLS) instead."
        )
        st.stop()

    return create_client(supabase_url, supabase_key)


supabase: Client = _create_supabase_client()
