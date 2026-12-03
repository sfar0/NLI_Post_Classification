import pandas as pd
import os

# path of data sets
curr_dir_path = os.path.dirname(__file__)
ds_dir_path = os.path.join(curr_dir_path , "../ds")

COLS = ["post_id", "article_id", "text", "author", "date"]

df_cma = pd.DataFrame({
    "id":    ["CMA-WATER", "CMA-WAR", "CMA-PESTS", "CMA-JOURNEY", "CMA-BUILD"],
    "frame": ["WATER", "WAR", "PESTS/DISEASE", "JOURNEY", "BUILDINGS/STRUCTURE"],
    "hyp":   [
         "The text describes refugees as a flood or a wave.",
         "The text describes refugees as an invasion or an attack.",
         "The text describes refugees as vermin or a disease.",
         "The text describes migration as a journey or a path.",
         "The text talks about borders using words like wall, door or house.",
    ],
})

frames_hyps = [
 # Responsibility (R1-R5)
 "The text says the government should handle the problem.",
 "The text says the government is responsible for the problem.",
 "The text suggests a solution to the problem.",
 "The text blames people or groups other than the government.",
 "The text says someone must act now.",
 # Conflict (C5-C9)
 "The text says two groups or parties disagree with each other.",
 "The text blames a political party, a president, or the government.",
"The text gives arguments from both supporters and opponents.",
 "The text talks about winners and losers.",
 "The text praises one side compared with another.",
 # Human Interest (HI9-HI12)
 "The text gives a personal example of a person affected.",
 "The text describes the suffering of a specific person or family.",
 "The text describes how people are personally affected.",
 "The text talks about someone's private life.",
 # Economic (EC13-EC17)
 "The text mentions money lost or gained.",
 "The text mentions the cost of something.",
 "The text mentions the economic results of acting or not acting.",
 "The text mentions economic effects on a country or group.",
 "The text says money or aid should be given.",
 # Morality (M17-M20)
 "The text contains a moral message.",
 "The text mentions God or religion.",
 "The text says how people or the government should behave.",
 "The text judges a group's behavior as right or wrong.",
]

# for spacy by using dictionary
VERBS = {   # lemmas
 "Responsibility": {"fix", "handle", "solve", "intervene", "cause", "fund", "prevent"},
 "Conflict":       {"attack", "blame", "accuse", "oppose", "veto", "block", "refuse", "reject"},
 "Human Interest": {"suffer", "flee", "die", "drown", "starve", "protect", "worry"},
 "Economic":       {"pay", "cost", "afford", "tax", "spend", "waste"},
 "Morality":       {"deserve", "judge", "condemn", "forgive", "pray", "bless", "shame"},
}
NOUNS = {
 "Economic":       {"money", "dollar", "welfare", "job", "budget", "tax", "debt"},
 "Human Interest": {"family", "child", "mother", "victim", "baby" , "humanitarian"},
 "Conflict":       {"genocide"},
 "Morality":       {"god", "jesus", "christian", "faith", "evil", "hypocrite", "mercy"},
}
REGEX = {
 "Economic":       [r"\btax(payer)?s?\b", r"\bcan'?t afford\b", r"\bwho pays\b"],
 "Human Interest": [r"\bmy (family|kids?|children)\b", r"\bloved ones\b", r"\bwomen and children\b"],
 "Morality":       [r"\bthe right thing\b", r"\bgod bless\b", r"\bchristian values\b"],
}

ADJECTIVES = {
 "Responsibility": {"responsible", "accountable", "liable", "guilty", "negligent",
                    "incompetent", "inept", "irresponsible", "capable", "obligated"},
 "Conflict":       {"opposed", "divided", "hostile", "bitter", "angry", "aggressive",
                    "partisan", "controversial", "heated", "against", "pro", "anti",
                    "weak", "corrupt", "radical", "extreme"},
 "Human Interest": {"innocent", "helpless", "desperate", "homeless", "orphaned",
                    "hungry", "scared", "afraid", "heartbreaking", "tragic",
                    "traumatized", "vulnerable", "poor", "sick", "suffering", "dead"},
 "Economic":       {"expensive", "costly", "cheap", "free", "broke", "poor",
                    "wealthy", "rich", "unemployed", "affordable", "bankrupt",
                    "financial", "economic", "taxpayer"},
 "Morality":       {"moral", "immoral", "evil", "wrong", "right", "good", "bad",
                    "sinful", "righteous", "decent", "shameful", "hypocritical",
                    "compassionate", "selfish", "cruel", "unchristian", "holy", "godly"},
}

REGEX = {f: [re.compile(p, re.I) for p in ps] for f, ps in REGEX.items()}
ENT_FRAMES = {"Responsibility": {"ORG", "GPE", "PERSON"}, "Conflict": {"NORP", "ORG", "PERSON"}}
















# IN PROGRESS
# dictionary feel free to add/pop words from it
seeds = {
    "WATER":   ["flood", "wave", "tide", "flow", "stream", "trickle", "drown", "surge"],
    "WAR":     ["invasion", "attack", "battle", "fight", "defense", "siege", "assault"],
    "PESTS":   ["vermin", "infestation", "plague", "swarm", "disease", "contamination"],
    "JOURNEY": ["journey", "path", "route", "destination", "flight", "road"],
    "BUILD":   ["wall", "door", "house", "foundation", "gate", "fence"],
}
for  s in seeds.keys():
    res = expand(seeds[s])
    seeds[s] = res
#print("seed after expanding")
#pprint.pprint(seeds)

