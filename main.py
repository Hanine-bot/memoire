from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

model=OllamaLLM(model="llama3.2")
template="""
you are an expert in analyse data
analyse this text as an expert{text}
here is the quesrtion to answer :{question}

"""

# إنشاء القالب والبرومبت
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model
# امسح السطور القديمة (15-19) وحط هذا في بلاصتهم
print("--- AI Agent Ready ---")
while True:
    user_q = input("Ask me something (or type 'exit'): ")
    if user_q.lower() == 'exit':
        break
    
    # هنا نبعثو السؤال في الخانة اللي يحتاجها الـ Template
    response = chain.invoke({"text": "General Context", "question": user_q})
    print("\nAI Response:")
    print(response)
    print("-" * 30)