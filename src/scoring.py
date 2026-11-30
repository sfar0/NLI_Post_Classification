from transformers import pipeline , AutoTokenizer , AutoModelForSequenceClassification
import torch
import pandas as pd

MODEL_NAME = "MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli"

class ScoreNLI:
    device = "cuda" if torch.cuda.is_available() else "cpu"
    def __init__(self ,model_name=MODEL_NAME):
        self.tokinizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name, dtype=torch.float32).eval()
        # it  uses ur gpu or cpu  for torch
        self.model.to(self.device)
        # We need this later  for calculating
        self.ent_idx = self.model.config.label2id["entailment"]

    def check(self):
        print(self.model.config.label2id)
        print(self.model.config.dtype)
        print(next(self.model.parameters()).device)

    def score_nli(self , text, hyps, batch_size=8):
        scores = []
        for i in range(0, len(hyps), batch_size):
            batch = hyps[i:i+batch_size]
            inputs = self.tokinizer([text] * len(batch), batch,
                         return_tensors="pt", padding=True, truncation=True)
            inputs = {k: v.to(self.device) for k, v in inputs.items()}
            with torch.no_grad():
                logits = self.model(**inputs).logits          # 3 numbers per pair
            probs = torch.softmax(logits.float(), dim=-1)
            scores += probs[:, self.ent_idx].tolist()         # We keep only entailment
        return scores
    def df_nli_scoreNAGG(self ,df , hyps , hyps_ids , category_hyps):
        res = []
        for _ ,row in df.iterrows():
            text = row["text"]
            s = self.score_nli(text,hyps) #hyp_texts
            for hid, fr, h, sc in zip(hyps_ids, category_hyps, hyps, s): #hyp_texts
                res.append({
                        "article_id": row["article_id"],
                        "post_id": row["post_id"],
                        "text": text,
                        "hyp_id": hid,
                        "frame": fr,
                        "hypothesis": h,
                        "score": round(sc, 3),
                    })
        return pd.DataFrame(res)

    def aggregate_score_frame(self, d):
        frames_wide = (d.groupby(["post_id", "frame"])["score"].mean()
                        .unstack("frame").round(3))
        posts = (d[["article_id", "post_id", "text"]]
                 .drop_duplicates("post_id").set_index("post_id"))
        return posts.join(frames_wide)




