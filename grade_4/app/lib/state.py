from __future__ import annotations

import streamlit as st

from lib.db import delete_session, user_from_session


def _ensure_query_session_token() -> None:
    token = st.session_state.get("session_token")
    if token and st.query_params.get("session") != token:
        st.query_params["session"] = token


def restore_login() -> bool:
    if st.session_state.get("user"):
        _ensure_query_session_token()
        return True

    token = st.query_params.get("session")
    if not token:
        return False

    user = user_from_session(str(token))
    if not user:
        try:
            del st.query_params["session"]
        except Exception:
            pass
        return False

    st.session_state.user = dict(user)
    st.session_state.session_token = str(token)
    _ensure_query_session_token()
    return True


def require_login() -> bool:
    return restore_login()


def logout() -> None:
    token = st.session_state.get("session_token") or st.query_params.get("session")
    if token:
        delete_session(str(token))
    try:
        del st.query_params["session"]
    except Exception:
        pass
    for key in ['user', 'session_token']:
        if key in st.session_state:
            del st.session_state[key]
