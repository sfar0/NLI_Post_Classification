import re , html
from .constant import COLS
import pandas as pd
from nltk.tokenize import TweetTokenizer

xt = TweetTokenizer(preserve_case=False, reduce_len=True, strip_handles=True)

def clean_text(t):
    t = html.unescape(t)
    t = re.sub(r"https?://\S+", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    tokens = xt.tokenize(t)
    t = " ".join(tokens)
    return t

# unify the data frame column and clean the text
def to_common(df, text, author, date, article_id, is_article, post_id):
    out = pd.DataFrame({
        "post_id":    post_id.astype(str),
        "article_id": article_id.astype(str),
        "is_article": is_article,
        "text":       text.astype(str).apply(clean_text),
        "author":     author.astype(str),
        "date":       pd.to_datetime(date, errors="coerce", utc=True).dt.tz_localize(None),
    })
    return out[~out["is_article"]].drop(columns="is_article")[COLS]

# label the manual extracted data as first
def normilize_first_ds(first ,set_name):
    f = first[first["Set"] == set_name]
    return to_common(f, f["Text"], f["Handle"], f["Date"], f["article_id"],
                     f["Text"].str.startswith("ARTICLE:"), f["pid"])

# Get random sample we can use it later idk
#def random_part(big, n=100, seed=42):
#    b = big[big["lang"] == "en"].copy()
#    b["pid"] = "r_" + b["id"].astype(str)
#    c = to_common(b, b["text"], b["author_id"], b["created_at"],
#                  b["conversation_id"], b["type"] == "post", b["pid"], "random")
#    return c.drop_duplicates("text").sample(n, random_state=seed)


# this for second ds because it is different from the first
def normilize_second_ds(df):
    d = df[df["lang"] == "en"].copy()
    d["pid"] = d["id"].astype(str)
    c = to_common(d, d["text"], d["author_id"], d["created_at"],
                  d["conversation_id"], d["type"] == "post", d["pid"])
    return c.drop_duplicates("text")

# merge first and second (or random) df
def merge(first_df, second_df):
    m = pd.concat([first_df, second_df], ignore_index=True)
    m = m[m["text"] != "nan"]
    m = m.drop_duplicates("text")     # keeps the first copy if a tweet is in both
    assert m["post_id"].is_unique
    return m


