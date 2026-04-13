from data_extract import extract_text
from prediction import model1,model2
from classification_rule import classify



resume_path = fr"c:\Users\Anurag Lawaniya\OneDrive\Documents\Anurag_Lawaniya_Resume.pdf" 
jd_path = fr"C:\Users\Anurag Lawaniya\Downloads\jd.pdf"

resume_text = extract_text(resume_path)
jd_text = extract_text(jd_path)

resume_jd_match_score = model1(resume_text,jd_text)
resume_score = model2(resume_text)

print("\n EXTRACTED RESUME TEXT:\n")
print(resume_text)
print("\n EXTRACTED JD TEXT:\n")
print(jd_text)

print("Resume-JD match Score = ",resume_jd_match_score)
print("Resume Quality Score = ",resume_score)

Final_result = classify(resume_jd_match_score,resume_score)
print(Final_result)
