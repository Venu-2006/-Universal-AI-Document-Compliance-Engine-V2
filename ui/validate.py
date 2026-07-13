import os
import sys
import subprocess

import streamlit as st
import streamlit.components.v1 as components


def show():

    st.title("🏢 Enterprise Compliance Validation Engine")

    st.markdown("---")

    docspec = st.file_uploader(
        "Upload Document Specification (.docx)",
        type=["docx"]
    )

    xml = st.file_uploader(
        "Upload XML File (.xml)",
        type=["xml"]
    )

    pdf = st.file_uploader(
        "Upload Generated PDF (.pdf)",
        type=["pdf"]
    )

    st.markdown("---")

    if st.button(
        "🚀 Evaluate Compliance",
        use_container_width=True
    ):

        if not docspec or not xml or not pdf:

            st.error("Please upload all files.")

            return

        os.makedirs("input", exist_ok=True)

        with open("input/docspec.docx", "wb") as f:
            f.write(docspec.getbuffer())

        with open("input/input.xml", "wb") as f:
            f.write(xml.getbuffer())

        with open("input/generated.pdf", "wb") as f:
            f.write(pdf.getbuffer())

        with st.spinner("Running Enterprise Compliance Engine..."):

            result = subprocess.run(

                [sys.executable, "app.py"],

                capture_output=True,

                text=True

            )

        if result.returncode != 0:

            st.error("Evaluation Failed")

            st.code(result.stderr)

            return

        st.success("✅ Compliance Evaluation Completed")

        report = "output/compliance_report.html"

        if os.path.exists(report):

            with open(
                report,
                "r",
                encoding="utf-8"
            ) as f:

                html = f.read()

            components.html(

                html,

                height=900,

                scrolling=True

            )