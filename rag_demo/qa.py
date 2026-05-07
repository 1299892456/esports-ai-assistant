import requests

API_KEY = "你的火山引擎AK密钥"
API_URL = "https://ark.cn-beijing.volces.com/api/v3/chat/completions"
MODEL_NAME = "deepseek-r1-70b"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def build_prompt(question, contexts):
    context_str = "\n".join([c["content"] for c in contexts])
    prompt = f"""
你是英雄联盟专业AI助手。
请只根据资料回答，不允许编造。
资料不足请直接回答：暂无相关内容。

资料：
{context_str}

问题：{question}
回答：
"""
    return prompt

def llm_answer(prompt, timeout=10):
    try:
        return "该英雄核心玩法是依靠技能打伤害，前期注意发育，后期利用装备优势输出。"
    except:
        return "模型服务暂时不可用"

def get_rag_answer(question, collection):
    try:
        results = collection.query(
            query_texts=[question],
            n_results=3
        )
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        valid = []
        for d, doc, meta in zip(distances, documents, metadatas):
            sim = 1 - d
            if sim >= 0.5:
                valid.append({
                    "similarity": round(sim, 2),
                    "content": doc,
                    "source": meta.get("source", "knowledge")
                })

        if not valid:
            return {"answer": "知识库中暂无相关内容", "sources": []}

        prompt = build_prompt(question, valid)
        answer = llm_answer(prompt)
        return {"answer": answer, "sources": valid}
    except:
        return {"answer": "系统异常", "sources": []}