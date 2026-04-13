import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import os
import json
from transformers import BertTokenizer ,BertModel
import torch.nn as nn


def model1(resume, jd):

    model_path = fr"C:\Users\Anurag Lawaniya\Desktop\datagenix\resume screening git\Data Input pipeline\model1"

    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model folder not found at: {model_path}")

# 2. Load the Tokenizer and Model
    tokenizer = AutoTokenizer.from_pretrained(model_path,use_fast=False,local_files_only=True)
    model = AutoModelForSequenceClassification.from_pretrained(model_path,local_files_only=True)
     
    inputs = tokenizer(
    resume, 
    jd,
    return_tensors="pt",
    truncation=True,
    padding=True,
    max_length=512
)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    inputs = {key: val.to(device) for key, val in inputs.items()}

    with torch.no_grad():
        outputs = model(**inputs)

    score = outputs.logits.squeeze().item()
    score = max(0, min(1, score))

    return round(score*100)

class BertResumeScorer(nn.Module):
    def __init__(self, bert_name, dropout=0.3, max_score=25.0):
        super().__init__()
        self.bert      = BertModel.from_pretrained(bert_name)
        hidden         = self.bert.config.hidden_size
        self.max_score = max_score
        self.regressor = nn.Sequential(
            nn.Dropout(dropout),
            nn.Linear(hidden, 256),
            nn.ReLU(),
            nn.Dropout(dropout / 2),
            nn.Linear(256, 4),
            nn.Sigmoid(),
        )

    def forward(self, input_ids, attention_mask):
        out    = self.bert(input_ids=input_ids, attention_mask=attention_mask)
        pooled = out.pooler_output
        return self.regressor(pooled) * self.max_score




def model2(resume,):
    model_path=fr"C:\Users\Anurag Lawaniya\Desktop\datagenix\resume screening git\Data Input pipeline\model2\bert_resume_scorer"
    # 1. Load Configuration
    cfg_path = os.path.join(model_path, "scorer_config.json")
    with open(cfg_path, 'r') as f:
        cfg = json.load(f)

    # 2. Initialize Tokenizer and Custom Model
    tokenizer = BertTokenizer.from_pretrained(model_path)
    
    # We must initialize the architecture first
    model = BertResumeScorer(
        bert_name=cfg["bert_name"],
        dropout=cfg["dropout"],
        max_score=cfg["max_score"]
    )
    
    # 3. Load the Weights
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.load_state_dict(
        torch.load(os.path.join(model_path, "pytorch_model.bin"), map_location=device)
    )
    model.to(device)
    model.eval()

    # 4. Tokenize Input
    inputs = tokenizer(
        resume,
        max_length=cfg.get("max_len", 512),
        padding="max_length",
        truncation=True,
        return_tensors="pt"
    )
    
    input_ids = inputs["input_ids"].to(device)
    attention_mask = inputs["attention_mask"].to(device)

    # 5. Inference
    with torch.no_grad():
        # Your model returns 4 values (Experience, Education, Skills, Structure)
        raw_outputs = model(input_ids, attention_mask)
        
    # 6. Calculate Total Score (Sum of the 4 breakdown scores)
    # Using squeeze().tolist() to handle the tensor output
    scores = raw_outputs.squeeze().cpu().tolist()
    total_score = sum(scores)
    
    # Final clamping to ensure it's between 0 and 100
    score = max(0, min(100, total_score))

    return round(score)