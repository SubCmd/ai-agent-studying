import json

llm_output = '{"answer": "42", "confidence": 0.9'     # 닫는 괄호 빠짐 (LLM이 자주 하는 실수)
try:
    parsed = json.loads(llm_output)
except json.JSONDecodeError as e:
    print("LLM 출력 파싱 실패:", e)
    parsed = None