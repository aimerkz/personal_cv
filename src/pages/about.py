import streamlit as st

from src.config import PROFILE_IMAGE
from src.i18n import _
from src.utils import display_ed, get_hard_skills


def about_page() -> None:
    col1, col2 = st.columns(2, gap="small", vertical_alignment="center")
    with col1:
        st.image(PROFILE_IMAGE)

    with col2:
        st.title(_("Artem Merkulov"), anchor=False)
        st.write(_("Python Backend Developer"))
        st.write(_("Full time work, fully remote"))

    get_hard_skills()
    display_ed()


about_page()
