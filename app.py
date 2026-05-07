from flask import Flask, request, jsonify, send_from_directory
from match_analysis.analysis import analyze_match
from script_generator.generator import generate_script
from rag_demo.qa import get_rag_answer
from rag_demo.build_db import get_chroma_collection

app = Flask(__name__)
collection = get_chroma_collection()

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    data = request.get_json()
    match_data = data.get('match_data', '')
    result = analyze_match(match_data)
    return jsonify(result)

@app.route('/api/generate_script', methods=['POST'])
def api_generate_script():
    data = request.get_json()
    context = data.get('context', '')
    res = generate_script(context)
    return jsonify({"script": res})

@app.route('/api/rag_ask', methods=['POST'])
def api_rag_ask():
    data = request.get_json()
    question = data.get('question', '').strip()
    if not question:
        return jsonify({"answer": "请输入问题", "sources": []})
    res = get_rag_answer(question, collection)
    return jsonify(res)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)