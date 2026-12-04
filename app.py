import streamlit as st

from streamlit_template import Layout, render_layout

from pyrint3d.interfaz import render


def render_header() -> None:
    st.title("Pyrint3D")


def render_content() -> None:
    render()


def main() -> None:
    st.set_page_config(page_title="Pyrint3D", layout="wide")
    # La plantilla reduce el margen superior y la barra de Streamlit tapa el título.
    st.html("""
        <style>
        [data-testid="stMain"] [data-testid="stMainBlockContainer"]:has(.st-key-pyrint3d-shell) {
            padding-top: 4rem;
        }
        </style>
    """)
    layout = Layout(areas=(("content",),), columns=(1,), rows=(1,))
    render_layout(
        key="pyrint3d",
        horizontal=layout,
        vertical=layout,
        regions={"content": render_content},
        header=render_header,
    )


if __name__ == "__main__":
    main()
