
import streamlit as st
st.set_page_config(
    page_title="FileVault",
    page_icon="📁",
    layout="wide"
)

st.markdown("""
<style>

/* General text */
.stApp {
    font-size: 19px;
}

/* Main title */
h1 {
    font-size: 42px !important;
    font-weight: 800 !important;
    color: #17365D !important;
}

/* Section headings */
h2 {
    font-size: 32px !important;
    font-weight: 750 !important;
    color: #1E40AF !important;
}

h3 {
    font-size: 25px !important;
    font-weight: 700 !important;
    color: #1F2937 !important;
}

/* Paragraphs and labels */
p, label, .stMarkdown {
    font-size: 19px !important;
    color: #263445 !important;
}

/* Buttons */
.stButton button, .stDownloadButton button {
    font-size: 18px !important;
    font-weight: 700 !important;
    padding: 12px 20px !important;
}

/* File names */
[data-testid="stExpander"] summary {
    font-size: 19px !important;
    font-weight: 700 !important;
}

/* Improve table readability */
[data-testid="stDataFrame"] * {
    font-size: 16px !important;
}

/* Improve search and filter controls */
.stTextInput input,
.stSelectbox div,
.stFileUploader,
.stDownloadButton button {
    font-size: 17px !important;
}

/* Improve general readability */
.stCaption, small {
    font-size: 15px !important;
}

</style>
""", unsafe_allow_html=True)
import pandas as pd
import base64
from io import BytesIO

from s3_operations import (
    upload_file,
    download_file,
    delete_file,
    calculate_file_hash
)

from dynamodb_operations import (
    save_metadata,
    get_file_metadata,
    get_all_files,
    delete_metadata
)


st.title("📁 FileVault")
st.subheader("Smart Cloud Storage & File Analytics Platform")

def categorize_file(file_name):
    extension = file_name.lower().split(".")[-1]

    if extension in ["pdf", "doc", "docx", "txt", "xlsx", "csv", "ppt", "pptx"]:
        return "Documents"
    elif extension in ["jpg", "jpeg", "png", "gif", "webp"]:
        return "Images"
    elif extension in ["mp4", "mov", "avi", "mkv"]:
        return "Videos"
    else:
        return "Other"


# Upload section
st.header("📤 Upload Files")

uploaded_file = st.file_uploader(
    "Choose a file to upload"
)

if uploaded_file is not None:
    if st.button("Upload to FileVault"):
        try:
            file_bytes = uploaded_file.getvalue()
            file_hash = calculate_file_hash(file_bytes)

            existing_file = get_file_metadata(file_hash)

            if existing_file:
                st.warning("This file already exists! Duplicate detected.")
            else:
                category = categorize_file(uploaded_file.name)

                s3_key = f"{file_hash}_{uploaded_file.name}"

                upload_file(file_bytes, s3_key)

                try:
                    save_metadata(
                        file_hash,
                        uploaded_file.name,
                        len(file_bytes),
                        category,
                        s3_key
                    )
                    st.success("File uploaded successfully!")
                except Exception:
                    delete_file(s3_key)
                    raise

        except Exception as e:
            st.error(f"Upload failed: {e}")


# Retrieve files
st.header("📂 Your Stored Files")

try:
    files = get_all_files()

    if files:
        df = pd.DataFrame(files)

        # Search
        search = st.text_input("Search files by name")

        if search:
            df = df[
                df["file_name"].str.contains(
                    search, case=False, na=False
                )
            ]

        # Category filter
        categories = ["All"] + sorted(
            df["category"].dropna().unique().tolist()
        )

        selected_category = st.selectbox(
            "Filter by category",
            categories
        )

        if selected_category != "All":
            df = df[df["category"] == selected_category]

        st.dataframe(
            df[["file_name", "category", "file_size", "uploaded_at"]],
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Download or Delete")

        for _, file in df.iterrows():
            file_id = file["file_id"]
            file_name = file["file_name"]
            s3_key = file["s3_key"]

           
            with st.expander(f"📄 {file_name}"):

                try:
                    file_data = download_file(s3_key)

                    # Download button
                    st.download_button(
                        "⬇️ Download",
                        data=file_data,
                        file_name=file_name,
                        key=f"download_{file_id}"
                    )

                    # File Preview
                    st.subheader("👁️ File Preview")

                    extension = file_name.lower().split(".")[-1]

                    if extension in ["jpg", "jpeg", "png", "gif", "webp"]:
                        st.image(file_data, caption=file_name)

                    elif extension == "pdf":
                        pdf_base64 = base64.b64encode(file_data).decode("utf-8")

                        pdf_display = f"""
                        <iframe
                            src="data:application/pdf;base64,{pdf_base64}"
                            width="100%"
                            height="500"
                            type="application/pdf">
                        </iframe>
                        """

                        st.components.v1.html(
                            pdf_display,
                            height=520
                        )

                    elif extension in ["txt", "csv"]:
                        st.text(
                            file_data.decode("utf-8", errors="replace")
                        )

                    else:
                        st.info(
                            "Preview is unavailable for this file type. Please download it."
                        )

                except Exception as e:
                    st.error(f"Preview or download failed: {e}")

                # Delete button
                if st.button(
                    "🗑️ Delete",
                    key=f"delete_{file_id}"
                ):
                    try:
                        delete_file(s3_key)
                        delete_metadata(file_id)
                        st.success("File deleted successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Delete failed: {e}")

    else:
        st.info("No files uploaded yet.")

except Exception as e:
    st.error(f"Unable to retrieve files: {e}")


# Analytics section
st.header("📊 Storage Analytics")

try:
    all_files = get_all_files()

    if all_files:
        analytics_df = pd.DataFrame(all_files)

        total_files = len(analytics_df)
        total_size = analytics_df["file_size"].sum()
        largest_file = analytics_df.loc[
            analytics_df["file_size"].idxmax()
        ]

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Files", total_files)

        col2.metric(
            "Storage Used",
            f"{total_size / (1024 * 1024):.2f} MB"
        )

        col3.metric(
            "Largest File",
            largest_file["file_name"]
        )

        st.subheader("Files by Category")

        category_counts = analytics_df["category"].value_counts()

        st.bar_chart(category_counts)

    else:
        st.info("Upload files to see storage analytics.")

except Exception as e:
    st.error(f"Analytics unavailable: {e}")
