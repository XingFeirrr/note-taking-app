from flask import Blueprint, request, jsonify
from src.ai_function import generate_ai_content, rewrite_ai_content

ai_bp = Blueprint('ai', __name__)

@ai_bp.route('/ai-generate', methods=['POST'])
def ai_generate():
	data = request.get_json()
	keyword = data.get('keyword', '').strip() if data else ''
	if not keyword:
		return jsonify({'error': '缺少关键词'}), 400
	content = generate_ai_content(keyword)
	return jsonify({'content': content})

@ai_bp.route('/ai-rewrite', methods=['POST'])
def ai_rewrite():
	data = request.get_json()
	content = data.get('content', '').strip() if data else ''
	style = data.get('style', '').strip() if data else None
	custom_requirement = data.get('custom_requirement', '').strip() if data else None
	
	if not content:
		return jsonify({'error': 'Content is required'}), 400
	
	if not style and not custom_requirement:
		return jsonify({'error': 'Please select a style or provide custom requirement'}), 400
	
	rewritten_content = rewrite_ai_content(content, style, custom_requirement)
	return jsonify({'rewritten_content': rewritten_content})
