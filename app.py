import streamlit as st
import pandas as pd

st.set_page_config(page_title="Data Merger", layout="centered")
st.title("?? Data Merger Tool")
st.write("Unggah file Excel Anda, gabungkan, dan unduh hasilnya.")

uploaded_files = st.file_uploader("Pilih file Excel (.xlsx)", accept_multiple_files=True, type=['xlsx'])

if uploaded_files:
    if st.button("Proses & Gabungkan"):
        df_list = []
        with st.spinner('Sedang menggabungkan data...'):
            for file in uploaded_files:
                df = pd.read_excel(file)
                df['source_file'] = file.name
                df_list.append(df)
            
            master_df = pd.concat(df_list, ignore_index=True)
            
        st.success(f"Berhasil! {len(uploaded_files)} file digabung.")
        st.dataframe(master_df.head(5))
        
        csv = master_df.to_csv(index=False).encode('utf-8')
        st.download_button("?? Unduh Master Data (CSV)", data=csv, file_name="Master_Data.csv", mime="text/csv")