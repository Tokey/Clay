"""Word lists used by the feature extractor and the diagnostics.

Sources: function words (Mosteller & Wallace 1964 and common English function-word
lists), metadiscourse categories (Hyland 2005, "Metadiscourse"), reporting verbs
(Hyland 2002; Thompson & Ye 1991), and LLM-tell candidates (Kobak et al. 2024/2025;
Liang et al. 2024; Wikipedia "Signs of AI writing"). The LLM-tell list holds
CANDIDATES only: profiles.py checks each against the authors' own corpus, and only
items the authors (almost) never use become hard rules.
"""

FUNCTION_WORDS = """
a about above across after afterwards again against all almost alone along already also although always am among
amongst an and another any anyhow anyone anything anyway anywhere are around as at back be became because become
becomes becoming been before beforehand behind being below beside besides between beyond both but by can cannot
could did do does doing done down due during each either else elsewhere enough even ever every everyone everything
everywhere except few first for former formerly from further furthermore had has have having he hence her here
hereafter hereby herein hereupon hers herself him himself his how however i if in indeed instead into is it its
itself just last latter latterly least less many may me meanwhile might mine more moreover most mostly much must my
myself namely neither never nevertheless next no nobody none noone nor not nothing now nowhere of off often on once
one only onto or other others otherwise our ours ourselves out over own per perhaps rather same second several she
should since so some somehow someone something sometime sometimes somewhere still such than that the their theirs
them themselves then thence there thereafter thereby therefore therein thereupon these they third this those though
through throughout thru thus to together too toward towards under unless until up upon us very via was we well were
what whatever when whence whenever where whereafter whereas whereby wherein whereupon wherever whether which while
whither who whoever whole whom whose why will with within without would yet you your yours yourself yourselves
""".split()

HEDGES = """
about almost apparent apparently appear appeared appears approximately around assume assumed broadly could
doubt essentially estimate estimated generally indicate indicated indicates indicating largely likely mainly may maybe
might mostly often perhaps plausible plausibly possible possibly predominantly presumably probable probably quite
rather relatively roughly seem seemed seems somewhat sometimes suggest suggested suggesting suggests tend tended tends
typical typically uncertain unclear unlikely usually would
""".split()
HEDGE_PHRASES = ["to some extent", "in general", "in most cases", "on average", "more or less", "tend to",
                 "it is possible", "it is likely", "may be", "might be", "could be", "appears to", "seems to"]

BOOSTERS = """
actually always certain certainly clear clearly conclusively decidedly definite definitely demonstrate demonstrated
demonstrates demonstrating evident evidently indeed know known must never obvious obviously prove proved proves
really sure surely undeniably undoubtedly
""".split()
BOOSTER_PHRASES = ["in fact", "of course", "no doubt", "without doubt", "it is clear", "it is evident"]

ATTITUDE = """
admittedly amazing appropriate appropriately curious curiously desirable disappointing dramatic dramatically essential
expected fortunate fortunately hopefully important importantly inappropriate interesting interestingly prefer
preferable remarkable remarkably striking strikingly surprising surprisingly unexpected unexpectedly unfortunate
unfortunately unusual unusually
""".split()

SELF_MENTION = ["we", "our", "us", "ours", "ourselves", "i", "me", "my", "mine"]
ENGAGEMENT = ["note", "consider", "see", "recall", "imagine", "you", "your", "let", "suppose"]

TRANSITIONS = {
    "however": "contrast", "but": "contrast", "although": "contrast", "though": "contrast", "whereas": "contrast",
    "while": "contrast", "yet": "contrast", "nevertheless": "contrast", "nonetheless": "contrast",
    "conversely": "contrast", "instead": "contrast",
    "also": "addition", "additionally": "addition", "furthermore": "addition", "moreover": "addition",
    "besides": "addition", "further": "addition",
    "thus": "consequence", "therefore": "consequence", "hence": "consequence", "consequently": "consequence",
    "so": "consequence", "accordingly": "consequence", "thereby": "consequence",
    "similarly": "comparison", "likewise": "comparison",
    "overall": "summary", "finally": "sequence", "first": "sequence", "second": "sequence", "third": "sequence",
    "then": "sequence", "next": "sequence", "lastly": "sequence",
    "specifically": "elaboration", "namely": "elaboration", "particularly": "elaboration",
}
TRANSITION_PHRASES = {
    "in addition": "addition", "as well as": "addition", "on the other hand": "contrast", "in contrast": "contrast",
    "by contrast": "contrast", "as a result": "consequence", "for example": "example", "for instance": "example",
    "e.g.": "example", "i.e.": "elaboration", "in particular": "elaboration", "in general": "summary",
    "in summary": "summary", "in conclusion": "summary", "to summarize": "summary", "in short": "summary",
    "that is": "elaboration", "at the same time": "contrast", "even though": "contrast", "even so": "contrast",
    "in other words": "elaboration", "on average": "summary", "to this end": "consequence",
}

FRAME_MARKERS = ["first", "second", "third", "fourth", "finally", "lastly", "next", "then", "to begin",
                 "in conclusion", "in summary", "to summarize", "overall", "the rest of this paper",
                 "the remainder of this paper", "this section", "this paper", "this work", "this study"]

REPORTING_VERBS = """
show shows showed shown showing find finds found finding report reports reported present presents presented
propose proposes proposed suggest suggests suggested demonstrate demonstrates demonstrated indicate indicates
indicated observe observes observed examine examines examined investigate investigates investigated study studies
studied analyze analyzes analyzed analyse analysed evaluate evaluates evaluated measure measures measured explore
explores explored describe describes described discuss discusses discussed argue argues argued claim claims claimed
note notes noted conclude concludes concluded confirm confirms confirmed reveal reveals revealed identify identifies
identified compare compares compared assess assesses assessed determine determines determined test tests tested
quantify quantifies quantified model models modeled characterize characterizes characterized
""".split()

# Candidate LLM tells. Each entry: phrase (lowercase regex) -> (category, plain replacement suggestion).
LLM_TELL_CANDIDATES = {
    r"\bdelv(e|es|ed|ing)\b": ("lexical", "look at / study / examine"),
    r"\btapestr(y|ies)\b": ("lexical", "(drop the metaphor)"),
    r"\bintricac(y|ies)\b": ("lexical", "details"),
    r"\bintricate(ly)?\b": ("lexical", "complex / detailed"),
    r"\bmeticulous(ly)?\b": ("lexical", "careful(ly)"),
    r"\bcommendabl(e|y)\b": ("lexical", "(drop)"),
    r"\bpivotal\b": ("lexical", "important / key"),
    r"\bparamount\b": ("lexical", "important"),
    r"\bmultifaceted\b": ("lexical", "(name the facets)"),
    r"\bnuanced?\b": ("lexical", "(be specific)"),
    r"\blandscape\b": ("lexical", "field / area (or drop)"),
    r"\brealm\b": ("lexical", "area / field"),
    r"\bunderscor(e|es|ed|ing)\b": ("lexical", "show"),
    r"\bshowcas(e|es|ed|ing)\b": ("lexical", "show"),
    r"\bleverag(e|es|ed|ing)\b": ("lexical", "use"),
    r"\bharness(es|ed|ing)?\b": ("lexical", "use"),
    r"\bfoster(s|ed|ing)?\b": ("lexical", "help / support"),
    r"\bgarner(s|ed|ing)?\b": ("lexical", "get / receive"),
    r"\bbolster(s|ed|ing)?\b": ("lexical", "support / strengthen"),
    r"\bembark(s|ed|ing)?\b": ("lexical", "start"),
    r"\bunveil(s|ed|ing)?\b": ("lexical", "show / present"),
    r"\bunravel(s|ed|ing|led|ling)?\b": ("lexical", "explain / understand"),
    r"\bunlock(s|ed|ing)?\b": ("lexical", "enable"),
    r"\bempower(s|ed|ing)?\b": ("lexical", "let / allow"),
    r"\bstreamlin(e|es|ed|ing)\b": ("lexical", "simplify"),
    r"\bseamless(ly)?\b": ("lexical", "(drop or be specific)"),
    r"\bholistic(ally)?\b": ("lexical", "(be specific)"),
    r"\bsynerg(y|ies|istic)\b": ("lexical", "(be specific)"),
    r"\bparadigm(s)?\b": ("lexical", "approach / model"),
    r"\bcutting[- ]edge\b": ("lexical", "recent / current"),
    r"\bgroundbreaking\b": ("lexical", "new"),
    r"\btransformative\b": ("lexical", "(drop)"),
    r"\brevolutioni[sz](e|es|ed|ing)\b": ("lexical", "change"),
    r"\bgame[- ]changer\b": ("lexical", "(drop)"),
    r"\binvaluable\b": ("lexical", "useful"),
    r"\bnoteworthy\b": ("lexical", "(drop or say why)"),
    r"\bnotabl(e|y)\b": ("lexical", "(drop) / in particular"),
    r"\bremarkabl(e|y)\b": ("lexical", "(drop)"),
    r"\bprofound(ly)?\b": ("lexical", "large / strong"),
    r"\btestament\b": ("lexical", "(drop)"),
    r"\bintriguing(ly)?\b": ("lexical", "interesting / (drop)"),
    r"\bever[- ]evolving\b": ("lexical", "(drop)"),
    r"\brapidly evolving\b": ("lexical", "(drop)"),
    r"\bvibrant\b": ("lexical", "(drop)"),
    r"\bmyriad\b": ("lexical", "many"),
    r"\bplethora\b": ("lexical", "many"),
    r"\binterplay\b": ("lexical", "interaction / relationship"),
    r"\bfacets?\b": ("lexical", "aspect / part"),
    r"\bshed(s|ding)? light\b": ("lexical", "show / explain"),
    r"\bpav(e|es|ed|ing) the way\b": ("lexical", "enable"),
    r"\ba deeper understanding\b": ("lexical", "understanding"),
    r"\bvaluable insights?\b": ("lexical", "(say what was learned)"),
    r"\bkey insights?\b": ("lexical", "(say what was learned)"),
    r"\bendeavou?rs?\b": ("lexical", "work / effort"),
    r"\butiliz(e|es|ed|ing|ation)\b": ("lexical", "use"),
    r"\bfacilitat(e|es|ed|ing)\b": ("lexical", "help / allow"),
    r"\bencompass(es|ed|ing)?\b": ("lexical", "include"),
    r"\bcommenc(e|es|ed|ing)\b": ("lexical", "start / begin"),
    r"\baforementioned\b": ("lexical", "this / these"),
    r"\bplays? an? (crucial|pivotal|vital|key|critical|essential|significant) role\b": ("phrase", "matters for / affects"),
    r"\bserves? as an?\b": ("phrase", "is a"),
    r"\bstands? as an?\b": ("phrase", "is a"),
    r"\bit is (important|worth|crucial|essential) (to note|noting)\b": ("phrase", "(drop; just say it)"),
    r"\bit should be noted\b": ("phrase", "(drop; just say it)"),
    r"\bin today'?s\b": ("phrase", "(drop)"),
    r"\bin the (ever|fast)[- ]\w+\b": ("phrase", "(drop)"),
    r"\bin the realm of\b": ("phrase", "in"),
    r"\bnot only\b[^.]{1,80}\bbut also\b": ("structure", "split into two plain statements"),
    r"\ba (wide|broad|diverse) (range|array|variety) of\b": ("phrase", "many / several (or list them)"),
    r"\bcrucial(ly)?\b": ("lexical", "important"),
    r"\bvital\b": ("lexical", "important"),
    r"\bcomprehensive\b": ("lexical", "complete / full (or drop)"),
    r"\brobust(ly|ness)?\b": ("lexical", "(technical sense only) / reliable"),
    r"\bnovel\b": ("lexical", "new"),
    r"\bdiverse\b": ("lexical", "different / varied"),
    r"\bensur(e|es|ed|ing)\b": ("lexical", "make sure"),
    r"\benhanc(e|es|ed|ing|ement|ements)\b": ("lexical", "improve / improvement"),
    r"\bfurthermore\b": ("transition", "also / in addition"),
    r"\bmoreover\b": ("transition", "also / in addition"),
    r"\badditionally\b": ("transition", "also"),
    r"\bultimately\b": ("transition", "(drop)"),
    r"\bessentially\b": ("transition", "(drop)"),
    r"\barguably\b": ("transition", "(drop)"),
    r"\bin conclusion\b": ("transition", "(drop) / In summary"),
    r"\bthis (highlights|underscores|emphasizes|demonstrates|showcases|illustrates)\b": ("structure",
                                                                                       "say what the result means directly"),
    r",\s+(highlighting|underscoring|emphasizing|showcasing|reflecting|underlining|illustrating|paving|fostering|"
    r"ensuring|contributing|demonstrating)\b": ("structure", "end the sentence; start a new one if needed"),
}

EMOJI_RE = r"[\U0001F300-\U0001FAFF☀-➿]"

# Sentence openers grouped (lowercase first one/two tokens)
OPENER_CLASSES = {
    "the": "det_the", "this": "det_this", "these": "det_this", "that": "det_this", "our": "pron_our", "we": "pron_we",
    "in": "prep", "for": "prep", "with": "prep", "by": "prep", "on": "prep", "at": "prep", "from": "prep",
    "after": "prep", "during": "prep", "unlike": "prep", "as": "prep", "since": "sub", "while": "sub",
    "although": "sub", "because": "sub", "when": "sub", "if": "sub", "however": "transition", "thus": "transition",
    "also": "transition", "overall": "transition", "finally": "transition", "therefore": "transition",
    "furthermore": "transition", "moreover": "transition", "additionally": "transition", "similarly": "transition",
    "here": "adv", "there": "expletive", "it": "pron_it", "participants": "noun_subject", "players": "noun_subject",
}

# Canonical section types from heading text
SECTION_TYPES = [
    ("abstract", r"^abstract"),
    ("introduction", r"^(introduction|motivation)"),
    ("related_work", r"(related work|background|previous work|prior work|literature|related research)"),
    ("limitations", r"(limitation|threats to validity)"),
    ("future_work", r"^future work"),
    ("conclusion", r"(conclusion|summary|concluding|final remarks)"),
    ("discussion", r"(discussion|implications|comparison with other work|lessons)"),
    ("results", r"(result|analysis|evaluation|findings|performance|experience|statistical|demographics|"
                r"player behavior|qoe|accuracy|measurement)"),
    ("methodology", r"(method|approach|design|implementation|user study|study|experiment|procedure|setup|"
                    r"apparatus|participants|hardware|game|testbed|system|architecture|configuration|modification|"
                    r"conditions|task|tasks|software|tool|data collection|overview)"),
]
