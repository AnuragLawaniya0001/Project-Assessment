from flask import Blueprint, request, jsonify
from data_extract import extract_text
from prediction import model1, model2
from classification_rule import classify

analyze_bp = Blueprint('analyze', __name__)

@analyze_bp.route('/analyze', methods=['POST'])
def analyze():
    resume_file = request.files.get('resume')
    jd_file = request.files.get('jd')

    if not resume_file or not jd_file:
        return jsonify({"error": "Both files required"}), 400

    resume_text = extract_text(resume_file)
    jd_text = extract_text(jd_file)

    match_score = model1(resume_text, jd_text)
    resume_score = model2(resume_text)

    final_result = classify(match_score, resume_score)

    return jsonify(final_result)