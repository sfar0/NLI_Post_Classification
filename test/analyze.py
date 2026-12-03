import pandas as pd

def statistical_NLI(df , hyp_df ):
    comments = df[df["article_id"] != df["post_id"] ]
    item_stats = (comments.groupby(["frame", "hyp_id"])["score"]
                  .agg(mean="mean", std="std", max="max",
                       above_5=lambda s: (s > 0.5).mean())
                  .round(2)
                  .reset_index())

    hyp_text = hyp_df.set_index("id")["hyp"]
    item_stats["hypothesis"] = item_stats["hyp_id"].map(hyp_text)

    pd.set_option("display.max_colwidth", 70)
    display(item_stats.sort_values(["frame", "mean"], ascending=[True, False]))
    return comments

def top_posts(comments , df_hyp ,hyp_id, n=8, skip=0):
    hyp_text = df_hyp.set_index("id")["hyp"]
    d = comments[comments["hyp_id"] == hyp_id]
    d = d.sort_values("score", ascending=False).iloc[skip:skip + n]
    print(f"{hyp_id} | {hyp_text[hyp_id]}")
    pd.set_option("display.max_colwidth", 120)
    display(d[["post_id", "score", "text"]].reset_index(drop=True))
    return

