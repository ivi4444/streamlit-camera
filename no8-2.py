# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 09:50:08 2026

@author: yamasaki kaito
"""

import streamlit as st
from PIL import Image


st.title("Webカメラで画像を撮影")
picture=st.camera_input("カメラで撮影してください")
if picture is not None:
    image=Image.open(picture)
    st.image(image,caption="撮影した画像")
    st.download_button(
        label="撮影画像をダウンロード",
        data=picture.getvalue(),
        file_name="camera_image.jpg",
        mine="image/jpeg"
                             
        )
