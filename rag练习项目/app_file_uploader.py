import streamlit as st

#网页标题
st.title("知识库")

#文件上传
uploader_file = st.file_uploader(
    "上传txt文件",
    type=["txt"],
    accept_multiple_files=False     #仅允许上传一个文件
)

#如果上传了文件，显示文件信息
if uploader_file is not None:
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size / 1024

    st.subheader(f"文件名：{file_name}")
    st.write(f"文件类型：{file_type} | 文件大小：{file_size:.2f} KB")

    text = uploader_file.getvalue().decode("utf-8")
    st.write(text)