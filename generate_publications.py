import bibtexparser

SOFTWARE_DICT = {
    "human-ai co-design for clinical prediction models": "https://github.com/jjfenglab/HACHI",
    "a hierarchical decomposition for explaining ml performance discrepancies": "https://github.com/jjfeng/HDPD",
    "bayesian concept bottleneck models with llm priors": "https://github.com/jjfeng/bc-llm",
    "monitoring machine learning (ml)-based risk prediction algorithms in the presence of confounding medical interventions": "https://github.com/jjfeng/monitoring_ML_CMI",
    "ensembled sparse-input hierarchical networks for high-dimensional datasets": "https://pypi.org/project/EASIER-net/",
    "estimation of cell lineage trees by maximum-likelihood phylogenetics": "https://github.com/matsengrp/gapml",
    "sparse-input neural networks for high-dimensional nonparametric regression and classification": "https://github.com/jjfeng/spinn",
    "survival analysis of dna mutation motifs with penalized proportional hazards": "https://github.com/matsengrp/samm",
    "efficient nonparametric statistical inference on population feature importance using shapley values": "https://github.com/bdwilliamson/spvim_supplementary",
    "nonparametric variable importance using an augmented neural network with multi-task learning": "https://github.com/jjfeng/nnet_var_import",
    "gradient-based regularization parameter selection for problems with nonsmooth penalty functions": "https://github.com/jjfeng/nonsmooth-joint-opt",
    "deep generative models for t cell receptor protein sequences": "https://github.com/matsengrp/vampire/",
    "learning to safely approve updates to machine learning algorithms": "https://github.com/jjfeng/aACP_time_trends",
    "approval policies for modifications to machine learning-based software as a medical device: a study of bio-creep": "https://github.com/jjfeng/aACP",
    "bayesian logistic regression for online recalibration and revision of risk prediction models with performance guarantees": "https://github.com/jjfeng/bayesian_model_revision",
    "selective prediction-set models with coverage guarantees": "https://github.com/jjfeng/pc_SPS",
    "sequential algorithmic modification with test data reuse": "https://github.com/jjfeng/adaptive_SRGP",
    "is this model reliable for everyone? testing for strong calibration": "https://github.com/jjfeng/testing_strong_calibration",
    "designing monitoring strategies for deployed machine learning algorithms: navigating performativity through a causal lens": "https://github.com/jjfeng/monitoring_causally",
    "who experiences large model decay and why? a hierarchical framework for diagnosing heterogeneous performance drift": "https://github.com/jjfeng/shift",
    "when the domain expert has no time and the llm developer has no clinical expertise: real-world lessons from llm co-design in a safety-net hospital": "https://github.com/jjfenglab/social-wayfinder",
    "scaling medical device regulatory science using large language models": "https://github.com/jjfenglab/LLM-FDA-device",
    "llms judging llms: a simplex perspective": "https://github.com/jjfenglab/judging-llms-on-a-simplex",
    "adaptive auditing of ai systems with anytime-valid guarantees": "https://github.com/jjfenglab/safe-adaptive-testing",
    "expert evaluation of clinical ai tools on real point-of-care clinical queries": "https://github.com/jjfenglab/Real-POCQi-statistics",
    "``i know where to look,'' but does the llm? charting the gaps between clinical expert needs and unstructured data abstraction tools": "https://github.com/weill-cancer-hub-west-impact-ai/libretto",
    "learning to detect shifts in unstructured data streams via monitoring-by-betting": "https://github.com/jjfenglab/monitoring-by-betting",
    "learning the electronic health record at the minute-scale": "https://github.com/Kornblith-Lab/MINT-public",
}
TALK_DICT = {
    "towards a post-market monitoring framework for machine learning-based medical devices: a case study": "postmarket_monitoring_talk_short.pdf",
}
DATA_DICT = {
    "expert evaluation of clinical ai tools on real point-of-care clinical queries": "https://huggingface.co/datasets/jjfenglab/Real-POCQi",
}
POSTER_DICT = {
    "sequential algorithmic modification with test data reuse": "adaptive_SRGP.pdf",
    "is this model reliable for everyone? testing for strong calibration": "subgroup_poster.pdf",
    "towards a post-market monitoring framework for machine learning-based medical devices: a case study": "poster_neurips_regml_workshop.pdf",
    "designing monitoring strategies for deployed machine learning algorithms: navigating performativity through a causal lens": "clear_poster.pdf",
    "``who experiences large model decay and why?'' a hierarchical framework for diagnosing heterogeneous performance drift": "2025_07_16_icml_SHIFT_poster.pdf",
    "bayesian concept bottleneck models with llm priors": "poster_bc_llm.pdf",
    "human-ai co-design for clinical prediction models": "poster_hachi.pdf",
    "llms judging llms: a simplex perspective": "poster_llm_judge_simplex.pdf",
    "adaptive auditing of ai systems with anytime-valid guarantees": "poster_adaptive_auditing.pdf",
}
PROJECT_DICT = {
    "adaptive auditing of ai systems with anytime-valid guarantees": "project_adaptive_auditing.html",
}

# Paper type: a paper can have more than one (e.g. a methods paper with an applied component)
CATEGORY_LABELS = {
    "methods": "Methods",
    "applied": "Applied",
    "review": "Review",
    "perspective": "Perspective",
}
TOPIC_LABELS = {
    "prospect": "PROSPECT",
    "monitor": "Monitoring & updating",
    "eval": "Evaluation & auditing",
    "llm": "LLMs & generative AI",
    "interp": "Interpretability",
    "causal": "Causal inference",
    "regulatory": "Regulatory science",
    "hci": "Human-AI interaction",
    "prediction": "Clinical prediction models",
    "hdml": "High-dimensional statistics",
    "bio": "Computational biology",
    "outcomes": "Clinical outcomes research",
}
# Keyed by bibtex ID: (categories, topics)
TAG_DICT = {
    "Shi2026-xt": (["methods"], ["causal", "monitor", "llm"]),
    "Feng2019-nw": (["methods"], ["hdml", "interp"]),
    "Zou2025-iq": (["methods"], ["causal"]),
    "Vossler2026-ew": (["applied"], ["prospect", "llm"]),
    "Feng2026-ib": (["applied"], ["eval", "llm"]),
    "Vossler2026-eb": (["methods"], ["prospect", "causal", "llm"]),
    "Sivaraman2026-cc": (["applied"], ["llm", "hci"]),
    "Zhou2026-zy": (["methods"], ["monitor", "llm"]),
    "Garcia-Agundez2026-mz": (["applied"], ["monitor", "llm"]),
    "Sivaraman2026-rz": (["applied"], ["hci"]),
    "Zhou2026-hn": (["methods"], ["eval", "llm"]),
    "Williamson2020-lx": (["methods"], ["interp"]),
    "Davidsen2019-pq": (["methods"], ["bio"]),
    "Feng2019-zi": (["methods"], ["bio"]),
    "Feng2018-qn": (["methods"], ["hdml"]),
    "Feng2018-ez": (["methods"], ["interp"]),
    "Feng2020-ml": (["methods"], ["hdml"]),
    "Feng2019-lq": (["methods"], ["monitor", "regulatory"]),
    "Feng2019-aa": (["methods"], ["bio"]),
    "Feng2021-mf": (["methods"], ["monitor", "regulatory"]),
    "Feng2019-of": (["methods"], ["eval"]),
    "Feng_2022-wf": (["methods"], ["monitor"]),
    "Feng2020-ti": (["methods"], ["hdml"]),
    "Lazzareschi2022-qq": (["perspective"], ["outcomes"]),
    "Feng2022-mk": (["perspective"], ["monitor"]),
    "Esteva2022-ys": (["applied"], ["prediction"]),
    "Feng2022-xg": (["methods"], ["monitor", "regulatory"]),
    "Feng2024-in": (["methods"], ["monitor", "causal"]),
    "Singh2023-ln": (["methods"], ["eval"]),
    "Feng2023-in": (["methods", "applied"], ["monitor", "regulatory"]),
    "Wang2023-uf": (["applied"], ["prediction"]),
    "Sabbagh2023-hi": (["applied"], ["prediction"]),
    "Zamirpour2023-zw": (["applied"], ["prediction"]),
    "Miller2023-he": (["applied"], ["outcomes"]),
    "Sabbagh2023-aw": (["applied"], ["prediction"]),
    "Lin2023-zp": (["applied"], ["outcomes"]),
    "Steverson2023-hu": (["applied"], ["prospect", "prediction"]),
    "Haghighat2023-jc": (["applied"], ["outcomes"]),
    "Feng2022-az": (["methods"], ["monitor", "causal"]),
    "Feng2023-ua": (["methods"], ["eval"]),
    "Wang2024-ko": (["review"], ["prediction"]),
    "Friesner2024-ly": (["applied"], ["prediction"]),
    "Feng2024-ln": (["methods"], ["monitor", "interp"]),
    "Caudal2024-ou": (["applied"], ["bio"]),
    "Feng2025-rq": (["review"], ["monitor"]),
    "Bennett2025-xk": (["applied"], ["prospect", "prediction"]),
    "Kalimouttou2025-yd": (["applied"], ["causal"]),
    "Chang2025-yp": (["applied"], ["outcomes"]),
    "Singh2025-mu": (["methods"], ["monitor", "interp"]),
    "Ni2025-wx": (["review"], []),
    "Kolla2025-xl": (["applied"], ["monitor"]),
    "Foroutani2025-kr": (["applied"], ["outcomes"]),
    "Feng2025-um": (["methods"], ["interp", "llm"]),
    "Kothari2026-zo": (["applied"], ["prospect", "llm", "hci"]),
    "Obra2025-br": (["applied"], ["eval"]),
    "Vossler2025-uw": (["methods"], ["eval", "llm"]),
    "Li2026-sg": (["applied"], ["regulatory", "llm"]),
    "Chen2026-yo": (["applied"], ["llm"]),
    "Phelps2026-dh": (["applied"], ["prospect", "hci"]),
    "Sivaraman2026-sf": (["perspective"], ["hci"]),
    "van-Amsterdam2026-az": (["perspective"], ["monitor", "regulatory"]),
    "Jean2026-wm": (["methods"], ["prospect", "interp", "llm", "hci"]),
    "Vossler2026-jm": (["methods"], ["eval", "llm"]),
    "Narang2026-cj": (["applied"], ["eval", "llm"]),
    "Hong2026-ds": (["applied"], ["eval"]),
    "Forouzannia2026-ho": (["applied"], ["prediction"]),
    "Kim2026-vx": (["review"], []),
    "Foroutani2026-ip": (["applied"], ["outcomes"]),
    "Narang2026-mw": (["applied"], ["prediction", "llm"]),
    "Vossler2027-ew": (["applied"], ["prospect", "llm", "hci"]),
    "Kim2026-dg": (["applied"], ["outcomes", "regulatory"]),
    "Elia2026-bf": (["applied"], ["eval", "interp", "prediction"]),
}

def wrap_tags(entry, pub_str):
    if entry["ID"] not in TAG_DICT:
        print("WARNING: no tags for", entry["ID"])
    categories, topics = TAG_DICT.get(entry["ID"], ([], []))
    badges = "".join(
        '<span class="pub-tag pub-cat-%s">%s</span>' % (c, CATEGORY_LABELS[c]) for c in categories
    ) + "".join(
        '<span class="pub-tag pub-topic">%s</span>' % TOPIC_LABELS[t] for t in topics
    )
    return '<div class="publication" data-categories="%s" data-topics="%s" markdown="1">\n%s<br />\n%s\n</div>' % (
        " ".join(categories), " ".join(topics), pub_str, badges)

def filter_controls():
    cat_btns = ['<button class="filter-btn active" data-group="category" data-filter="all">All</button>']
    cat_btns += ['<button class="filter-btn" data-group="category" data-filter="%s">%s</button>' % (k, v) for k, v in CATEGORY_LABELS.items()]
    topic_btns = ['<button class="filter-btn active" data-group="topic" data-filter="all">All topics</button>']
    topic_btns += ['<button class="filter-btn" data-group="topic" data-filter="%s">%s</button>' % (k, v) for k, v in TOPIC_LABELS.items()]
    return """<link rel="stylesheet" type="text/css" href="publications.css">
<script src="publications_filter.js"></script>

<div class="pub-filters">
<div class="filter-row"><span class="filter-label">Type</span>%s</div>
<div class="filter-row"><span class="filter-label">Topic</span>%s</div>
<div class="filter-count"></div>
</div>
""" % ("".join(cat_btns), "".join(topic_btns))

def print_section(header, entry_list):
    return '\n\n<div class="pub-section" markdown="1">\n\n## %s\n\n%s\n\n</div>\n' % (header, print_entries(entry_list))

def print_entries(entry_list):
    return "\n\n".join(entry_list)

def convert_journal(journal):
    if journal == "ICML" or journal == "International Conference on Machine Learning":
        return "International Conference on Machine Learning (ICML)"
    return journal

BIBFILES = ["publications_preprint.bib", "publications.bib"] #, "publications_workshop.bib"]
OUTFILE = "publications.md"

bib_entries = []
for BIBFILE in BIBFILES:
    with open(BIBFILE, 'r') as bibtex_file:
        bib_database = bibtexparser.bparser.BibTexParser(common_strings=True).parse_file(bibtex_file)
    bib_entries += bib_database.entries

parsed_entries = {"preprints": []}
years = set()
# Parse entries
for entry in bib_entries:
    for key in entry.keys():
        entry[key] = entry[key].replace("\n", " ")
    print(entry)

    title = entry["title"].replace("{", "").replace("}", "")
    authors = entry["author"].split(" and ")
    # Get number of co-first authors (default 0)
    cofirst_count = int(entry.get("cofirst", 0))
    # Get number of co-last authors (default 0)
    colast_count = int(entry.get("colast", 0))
    last_names = []
    for i, author in enumerate(authors):
        last_name = author.split(", ")[0]
        last_name = "*%s*" % last_name if author == "Feng, Jean" else last_name
        # Add superscript star for co-first authors
        if cofirst_count > 0 and i < cofirst_count:
            last_name = last_name + "<sup>\*</sup>"
        # Add superscript star for co-last authors
        if colast_count > 0 and i >= len(authors) - colast_count:
            last_name = last_name + "<sup>\*</sup>"
        last_names.append(last_name)

    if len(last_names) > 1:
        author_str = ", ".join(last_names[:-1]) + " and " + last_names[-1]
    else:
        author_str = last_names[0]

    is_preprint = "journal" not in entry or entry["journal"] in ["arXiv", "bioRxiv", "ArXiv", "medRxiv"]
    url = entry["url"]

    if is_preprint:
        if "journal" in entry and entry["journal"] == "bioRxiv":
            journal = "bioRxiv"
        elif "journal" in entry and entry["journal"] == "medRxiv":
            journal = "medRxiv"
        else:
            journal = "arXiv"
        if title.lower() in SOFTWARE_DICT:
            print("FOUND")
            software = SOFTWARE_DICT[title.lower()]
            pub_str = "**%s**<br />\n%s<br />\n[\[%s\]](%s)[\[code\]](%s)" % (title, author_str, journal, url, software)
        else:
            print("NOT FOUND", title)
            pub_str = "**%s**<br />\n%s<br />\n[\[%s\]](%s)" % (title, author_str, journal, url)
        if title.lower() in DATA_DICT:
            pub_str += "[\[data\]](%s)" % DATA_DICT[title.lower()]
        if title.lower() in POSTER_DICT:
            pub_str += "[\[poster\]](%s)" % POSTER_DICT[title.lower()]
        if title.lower() in PROJECT_DICT:
            pub_str += "[\[demo\]](%s)" % PROJECT_DICT[title.lower()]
        if "award" in entry:
            pub_str += f" ***{entry['award']}***"
        parsed_entries["preprints"].append(wrap_tags(entry, pub_str))
    else:
        journal = convert_journal(entry["journal"])
        year = None if ("note" in entry and entry["note"] == "In press") else int(entry["year"])
        print("year is none", year)
        if year is not None:
            years.add(year)
            if title.lower() in SOFTWARE_DICT:
                print("FOUND")
                software = SOFTWARE_DICT[title.lower()]
                pub_str = "**%s**<br />\n%s<br />\n*%s*, %d<br />\n[\[paper\]](%s)[\[code\]](%s)" % (title, author_str, journal, year, url, software)
            else:
                print("NOT FOUND", title)
                pub_str = "**%s**<br />\n%s<br />\n*%s*, %d<br />\n[\[paper\]](%s)" % (title, author_str, journal, year, url)
        else:
            if title.lower() in SOFTWARE_DICT:
                print("FOUND")
                software = SOFTWARE_DICT[title.lower()]
                pub_str = "**%s**<br />\n%s<br />\n*%s*, In press<br />\n[\[paper\]](%s)[\[code\]](%s)" % (title, author_str, journal, url, software)
            else:
                pub_str = "**%s**<br />\n%s<br />\n*%s*, In press<br />\n[\[paper\]](%s)" % (title, author_str, journal, url)
        if title.lower() in DATA_DICT:
            pub_str += "[\[data\]](%s)" % DATA_DICT[title.lower()]
        if title.lower() in POSTER_DICT:
            pub_str += "[\[poster\]](%s)" % POSTER_DICT[title.lower()]
        if title.lower() in TALK_DICT:
            pub_str += "[\[slides\]](%s)" % TALK_DICT[title.lower()]
        if title.lower() in PROJECT_DICT:
            pub_str += "[\[demo\]](%s)" % PROJECT_DICT[title.lower()]
        if "award" in entry:
            pub_str += f" ***{entry['award']}***"
        if year not in parsed_entries:
            parsed_entries[year] = []
        parsed_entries[year].append(wrap_tags(entry, pub_str))

output_lines = [
"""---
layout: default
title: Publications
---
"""]
output_lines.append(filter_controls())

if None in parsed_entries:
    output_lines.append(print_section("In press", parsed_entries[None]))
output_lines.append(print_section("Preprints", parsed_entries["preprints"]))
for year in sorted(years, reverse=True):
    output_lines.append(print_section("%d" % year, parsed_entries[year]))
with open(OUTFILE, "w") as outfile:
    outfile.writelines(output_lines)

