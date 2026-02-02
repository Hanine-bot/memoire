import streamlit as st
import pandas as pd
from langchain_community.llms import Ollama
from langchain_experimental.agents import create_csv_agent
st.title("my agent")
#يقبل فقط csvزر رفع الملف
uploaded_file=st.file_uploader("choos csv file only" ,type="csv")
if uploaded_file is not None:
#حفظ الملف مؤقتا على القرص الصلب لقراءته لان العميل العميل يحتاج مسار فيزيائي للملف لضمان استقرار عملية المعالجة 
 with open("data.csv" ,"wb")as f:
    f.write(uploaded_file.getbuffer())
model=Ollama(model="llama3.2")
    #تجهيز الوكيل
agent= create_csv_agent(
        model,
       #نربط الوكيل بالملف الذي رفعناه
        "data.csv",
        #تعطي الاذن للوكيل لكتابة و تنفيد كود البايثون لذلك سميت خطيرة لكن الخطر يزول لان الوكيل محلي اي داخل بيئة مغلقة وبيس سحابي
        allow_dangerous_code=True,
        handle_parsing_errors=True,
    )
user_question=st.text_input("ask question about your file")
if user_question:
    with st.spinner("please wait"):
        response=agent.run(user_question)
    st.write(response)
