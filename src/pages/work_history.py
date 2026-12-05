import streamlit as st

from src.i18n import _
from src.utils import display_work_history


def work_history_page() -> None:
    st.title(_("Work History"))
    display_work_history()


work_history_page()
