from langchain_community.llms import Ollama
from langchain_experimental.agents.agent_toolkits import create_csv_agent

# 1. إعداد النموذج (العقل)
llm = Ollama(model="llama3")

# 2. إعداد المسار لملفك
file_path = "medical_data.csv"

# 3. إنشاء الوكيل (المدير)
# استخدمنا create_csv_agent لأنها أحدث وأسهل من initialize_agent
agent = create_csv_agent(
    llm, 
    file_path, 
    verbose=True, 
    allow_dangerous_code=True,
    handle_parsing_errores=True,
)

# 4. تشغيل الوكيل بسؤال مباشر
print("--- جاري تحليل البيانات ---")
agent.run("اقرأ ملف medical_data.csv استخرج لي اهتمامات الدراسات الطبية بين الربعين الأخيرين.")