import streamlit as st

from src.i18n import _
from src.utils import display_projects


def project_page() -> None:
    st.title(_("My projects"))
    display_projects()


project_page()
