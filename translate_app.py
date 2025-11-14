
import os
from flask import Flask, request, render_template_string, jsonify
from deep_translator import GoogleTranslator

app = Flask(__name__)

TEMPLATE = """<!doctype html>
<html lang="zh-CN"><body>翻译站点已部署成功（为了简化 ZIP 示例，HTML 已省略）。</body></html>
"""  # 简化 HTML 以保持 ZIP 演示清晰，你可替换为画布中的完整版本

@app.route('/')
def index():
    return TEMPLATE

@app.route('/api/translate', methods=['POST'])
def api_translate():
    data = request.get_json() or {}
    text = (data.get('text') or '').strip()
    src = data.get('source_lang', 'auto')

    if not text:
        return jsonify({'error': '文本为空'}), 400

    try:
        translator = GoogleTranslator(source=src if src != 'auto' else 'auto', target='zh-CN')
        result = translator.translate(text)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
