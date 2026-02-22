import io
import tempfile
import zipfile
from pathlib import Path

import dicom2nifti
import streamlit as st


st.set_page_config(page_title="DICOM to NIfTI Converter", layout="centered")

st.title("🧠 DICOM to NIfTI Converter")
st.write("Upload a ZIP that contains one DICOM series, then download the generated NIfTI file(s).")

uploaded_zip = st.file_uploader("Upload DICOM ZIP", type=["zip"])

if uploaded_zip is not None:
    if st.button("Convert to NIfTI"):
        with st.spinner("Extracting files and converting..."):
            try:
                with tempfile.TemporaryDirectory() as temp_dir:
                    temp_path = Path(temp_dir)
                    input_dir = temp_path / "dicom_input"
                    output_dir = temp_path / "nifti_output"
                    input_dir.mkdir(parents=True, exist_ok=True)
                    output_dir.mkdir(parents=True, exist_ok=True)

                    with zipfile.ZipFile(io.BytesIO(uploaded_zip.getvalue())) as archive:
                        archive.extractall(input_dir)

                    dicom2nifti.convert_directory(
                        str(input_dir),
                        str(output_dir),
                        compression=True,
                        reorient=True,
                    )

                    nifti_files = sorted(output_dir.glob("*.nii.gz")) + sorted(output_dir.glob("*.nii"))

                    if not nifti_files:
                        st.error("No NIfTI files were generated. Make sure the ZIP contains a valid DICOM series.")
                    else:
                        result_zip_path = temp_path / "nifti_results.zip"
                        with zipfile.ZipFile(result_zip_path, "w", zipfile.ZIP_DEFLATED) as zip_out:
                            for file_path in nifti_files:
                                zip_out.write(file_path, arcname=file_path.name)

                        st.success(f"Conversion complete. Generated {len(nifti_files)} file(s).")
                        st.download_button(
                            label="Download NIfTI ZIP",
                            data=result_zip_path.read_bytes(),
                            file_name="nifti_results.zip",
                            mime="application/zip",
                        )
            except Exception as exc:
                st.error(f"Conversion failed: {exc}")
else:
    st.info("Upload a ZIP file to begin.")