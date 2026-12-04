import streamlit as st
import pandas as pd


def show_literature_review_manager():

    st.title("📚 Literature Review Manager")

    st.write(
        "Record, organise and review academic sources "
        "in one place."
    )

    if "sources" not in st.session_state:
        st.session_state.sources = []

    st.header("Add a Research Source")

    with st.form("source_form"):

        title = st.text_input("Article or Research Title")
        authors = st.text_input("Author(s)")

        year = st.number_input(
            "Year of Publication",
            min_value=1900,
            max_value=2100,
            value=2026
        )

        publication = st.text_input("Journal or Publisher")
        doi = st.text_input("DOI or Source URL")

        aim = st.text_area("Research Aim or Objective")
        methodology = st.text_area("Research Methodology")
        findings = st.text_area("Key Findings")
        themes = st.text_area("Key Themes")
        limitations = st.text_area("Research Limitations")

        submitted = st.form_submit_button("Save Research Source")

        if submitted:
            if not title.strip() or not authors.strip():
                st.error("Please provide at least the title and author(s).")
            else:
                source = {
                    "Title": title,
                    "Authors": authors,
                    "Year": year,
                    "Publication": publication,
                    "DOI / URL": doi,
                    "Research Aim": aim,
                    "Methodology": methodology,
                    "Key Findings": findings,
                    "Key Themes": themes,
                    "Limitations": limitations
                }

                st.session_state.sources.append(source)
                st.success("Research source added successfully!")

    st.divider()

    st.header("Your Literature Review Library")

    if st.session_state.sources:

        df = pd.DataFrame(st.session_state.sources)

        st.metric("Total Sources Recorded", len(df))

        st.dataframe(
            df[["Title", "Authors", "Year", "Publication"]],
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Source Details")

        for source in st.session_state.sources:
            with st.expander(source["Title"]):
                for field, value in source.items():
                    st.markdown(f"**{field}:** {value or 'Not provided'}")

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Literature Review Records (CSV)",
            data=csv_data,
            file_name="literature_review_records.csv",
            mime="text/csv"
        )

    else:
        st.info(
            "No research sources have been added yet. "
            "Use the form above to record your first source."
        )

    st.divider()

    st.caption("OpenResearch Ghana | Literature Review Manager")

