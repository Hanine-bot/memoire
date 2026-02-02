import streamlit as st
import pandas as pd
from langchain_community.llms import Ollama
from langchain_experimental.agents import create_csv_agent
st.title("my agent")
uploaded_file=st.file_uploader("choos csv file only" ,type="csv",accept_multiple_files=False)
if uploaded_file is not None: 
 with open("data.csv" ,"wb")as f:
    f.write(uploaded_file.getbuffer())
    #نستعمل كاش ريسورس مش داتا لانه العميل فيه بيانات كبيرة وهذا يخلي الستريم لاينشئ عميل في كل مرة ول ينفذ كل الكود كل مرة
@st.cache_resource
def load_agent(file_path):
   model=Ollama(model="llama3.2")
   return create_csv_agent(
        model,
        "data.csv",
        verbose=True,
        allow_dangerous_code=True,
        handle_parsing_errors=True,
        )
agent=load_agent("data.csv")
user_question=st.text_input("ask question about your file")
if user_question:
    with st.spinner("please wait"):
        #كي نحب نحسن الاداء اكثر نزيد تعليمات حذا سؤال المستخدم
        response=agent.run(user_question)
    st.write(response)
