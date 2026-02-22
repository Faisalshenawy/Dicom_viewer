# DICOM Apps (Streamlit)

This repository contains medical imaging tools built with Streamlit.

## Apps

### 1) DICOM Volume Viewer
- Main file: `DIcome_Viewer.py`
- Purpose: Upload a DICOM series and inspect slices with basic volume statistics.

### 2) DICOM to NIfTI Converter (Web App)
- Main file: `Multi_organ_segmentation/dicom2nifti_streamlit.py`
- Purpose: Upload a ZIP of one DICOM series and download converted NIfTI file(s) as ZIP.

## Run Locally

From the repository root:

```bash
C:/Users/faisa/OneDrive/Desktop/Sites/venv/Scripts/python.exe -m pip install -r Multi_organ_segmentation/requirements.txt
C:/Users/faisa/OneDrive/Desktop/Sites/venv/Scripts/python.exe -m streamlit run Multi_organ_segmentation/dicom2nifti_streamlit.py
```

## Deploy on Streamlit Community Cloud

1. Go to https://share.streamlit.io
2. Click **New app**
3. Select repository: `Faisalshenawy/Dicom_viewer`
4. Branch: `main`
5. Main file path: `Multi_organ_segmentation/dicom2nifti_streamlit.py`
6. Click **Deploy**

## Input Format for Converter

- Upload a `.zip` file containing DICOM files for a single series.
- The app converts and provides a downloadable ZIP with `.nii` or `.nii.gz` outputs.
