import pandas as pd
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

# 1. قراءة البيانات الطبية
try:
    df = pd.read_csv("medical_data.csv")
    # استخراج الإحصائيات (المتوسط، الانحراف..) لتحليلها
    medical_summary = df.describe().to_string()
    raw_data = df.to_string()
except FileNotFoundError:
    print("خطأ: تأكد من وجود ملف medical_data.csv في نفس المجلد.")
    exit()

# 2. إعداد الموديل والقالب المختص
model = OllamaLLM(model="llama3.2")

template = """
You are a Medical Data Analyst Expert.
Here is the raw data and summary from a medical study:
{medical_info}

Based on this data, please:
1. Summarize the main findings.
2. Identify any patterns (e.g., correlation between age and glucose).
3. Provide a professional conclusion.
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

# 3. تنفيذ التحليل باستخدام invoke
print("--- Analyzing Medical Study Data... ---")
# نجمع البيانات الخام مع الإحصائيات في متغير واحد نرسله للقالب
result = chain.invoke({"medical_info": raw_data + "\n\nSummary Statistics:\n" + medical_summary})

print("\n--- AI Medical Analysis Report ---")
print(result)