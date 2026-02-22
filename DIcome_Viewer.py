import streamlit as st
import pydicom
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="DICOM Volume Viewer", layout="wide")

st.title("🧠 DICOM Volume Viewer")
st.write("Upload a DICOM image series to display it as a 3D volume.")

# 1. Enable multiple file upload
uploaded_files = st.file_uploader(
    "Select series files (Select multiple DICOM files)", 
    type=["dcm"], 
    accept_multiple_files=True
)

if uploaded_files:
    slices = []
    
    # Read all files and store them in a list
    with st.spinner('Processing and sorting files...'):
        for file in uploaded_files:
            try:
                ds = pydicom.dcmread(file)
                # Make sure the file contains pixel data
                if hasattr(ds, 'pixel_array'):
                    slices.append(ds)
            except Exception as e:
                continue

    if len(slices) == 0:
        st.error("No valid DICOM files were found.")
    else:
        # 2. Sorting – a very critical step!
        # Sort slices based on Z-axis position (ImagePositionPatient[2])
        # Or by InstanceNumber if position is unavailable
        try:
            slices.sort(key=lambda x: float(x.ImagePositionPatient[2]))
        except AttributeError:
            # Alternative sorting if ImagePositionPatient is not available
            slices.sort(key=lambda x: int(x.InstanceNumber))

        # 3. 3D Volume Construction
        # Stack the arrays together
        # Resulting shape: (number_of_slices, height, width)
        volume_3d = np.stack([s.pixel_array for s in slices])

        st.success(f"Volume loaded successfully! Dimensions: {volume_3d.shape}")
        
        # --- Display & Interaction ---
        col1, col2 = st.columns([1, 3])

        with col1:
            st.subheader("Display Controls")
            # Slider to choose slice number
            max_slice = len(slices) - 1
            slice_idx = st.slider("Slice Index", 0, max_slice, max_slice // 2)

            # Show some information about the current slice
            current_slice = slices[slice_idx]
            image_position = current_slice.get("ImagePositionPatient")
            z_position = image_position[2] if image_position is not None and len(image_position) > 2 else "N/A"
            st.info(f"Slice Position (Z): {z_position}")
            st.info(f"Slice Thickness: {current_slice.get('SliceThickness', 'N/A')} mm")

        with col2:
            st.subheader("Axial View")
            fig, ax = plt.subplots(figsize=(6, 6))
            
            # Display selected slice from 3D volume
            ax.imshow(volume_3d[slice_idx, :, :], cmap="gray")
            ax.axis("off")
            st.pyplot(fig)

        # Optional volume analysis
        with st.expander("📊 Volume Statistics"):
            st.write(f"Maximum Pixel Value (Max HU): {np.max(volume_3d)}")
            st.write(f"Minimum Pixel Value (Min HU): {np.min(volume_3d)}")
            st.write(f"Mean Pixel Value: {np.mean(volume_3d):.2f}")

else:
    st.info("Please select and upload all series files (Ctrl + A to select all).")