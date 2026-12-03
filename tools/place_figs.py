#!/usr/bin/env python3
"""Remove empty legacy <figure> blocks and place PBoD figures into chapter markdown.

Writes data/figures/chNN.json for the Hugo `fig` shortcode and inserts
{{< fig "N.M" >}} after the best-matching section; leftovers go to a gallery.
"""
import json, re, os, math, sys, collections

CONTENT, FIGS, DATA = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(DATA, exist_ok=True)

STOP = set("""a an the of and or in on to with by for from at as is are was were be been this that these those
which its it into than then there their show shows showing note arrow arrows arrowheads view low high power
magnification left right upper lower top bottom panel inset see fig figure cells cell normal tissue section
stain stained staining ihc periodic acid schiff case patient patients typical characteristic example
showing demonstrating demonstrates appearance gross microscopic photomicrograph schematic diagram illustration
features feature changes change type types disease diseases lesion lesions tumor tumors carcinoma carcinomas
neoplasm neoplasms malignant benign cyst cystic acute chronic common major causes cause pathogenesis schematic
human syndrome""".split())


ZH2EN = {
 "乳腺": "breast", "乳房": "breast", "乳腺癌": "carcinoma breast", "乳腺炎": "mastitis inflammatory", "纖維腺瘤": "fibroadenoma",
 "卵巢": "ovary ovarian", "囊腫": "cyst cystic", "外陰": "vulva vulvar", "子宮頸": "cervix cervical", "子宮內膜": "endometrium endometrial",
 "子宮": "uterus uterine myometrium", "妊娠": "pregnancy placenta gestational", "葡萄胎": "mole hydatidiform", "絨毛": "trophoblastic chorionic villi",
 "平滑肌瘤": "leiomyoma", "子宮內膜炎": "endometritis", "子宮內膜癌": "endometrial carcinoma type", "子宮頸癌": "cervix cervical cin squamous",
 "子宮內膜增生": "endometrial hyperplasia", "卵巢腫瘤": "ovary ovarian serous mucinous teratoma germ", "卵巢囊腫": "ovary ovarian follicle cysts", "內膜異位": "endometriosis", "增生": "hyperplasia", "癌": "carcinoma", "腫瘤": "tumor tumors neoplasm",
 "腦": "brain cerebral", "脑": "brain cerebral", "腦血管": "cerebrovascular", "脑血管": "cerebrovascular", "缺血": "ischemia ischemic infarct infarction",
 "出血": "hemorrhage", "顱內": "intracranial", "創傷": "trauma traumatic contusion", "水腫": "edema", "疝脫": "herniation", "水腦": "hydrocephalus",
 "腦膜炎": "meningitis", "膿腫": "abscess", "感染": "infection infections", "神經管": "neural tube anencephaly myelomeningocele", "畸形": "malformation",
 "周產期": "perinatal", "星狀細胞": "astrocyte astrocytes astrocytoma glioma", "寡樹突膠細胞": "oligodendrocyte oligodendroglioma",
 "微膠質": "microglia", "神經元": "neuron neurons neuronal", "脫髓鞘": "demyelinating myelin multiple sclerosis", "退化": "degenerative neurodegenerative",
 "甲狀腺": "thyroid", "結節": "nodule nodules", "副甲狀腺": "parathyroid", "腎上腺": "adrenal", "皮質": "cortex cortical", "髓質": "medulla pheochromocytoma",
 "腦下垂體": "pituitary", "糖尿病": "diabetes diabetic", "胰島": "islet islets", "第 1 型": "type", "第 2 型": "type",
 "病毒": "virus viral", "細菌": "bacteria bacterial", "黴菌": "fungi fungal", "原蟲": "protozoa", "蠕蟲": "helminths worms",
 "維生素": "vitamin", "肥胖": "obesity", "燒傷": "burns", "輻射": "radiation", "酒精": "alcohol", "藥物": "drug", "毒素": "toxic",
 "肝": "liver hepatic", "膽": "gallbladder biliary", "胰": "pancreas pancreatic", "腎": "kidney renal", "肺": "lung pulmonary",
 "心": "heart cardiac", "血管": "vessel vascular", "骨": "bone", "關節": "joint", "皮膚": "skin", "肌肉": "muscle", "周邊神經": "peripheral nerve neuropathy",
 "神經肌肉接合": "neuromuscular junction myasthenia", "骨骼肌": "skeletal muscle myopathy dystrophy", "水皰": "blistering bullous pemphigus",
 "發炎": "inflammation inflammatory", "胃": "stomach gastric", "食道": "esophagus esophageal", "腸": "intestine bowel colon", "吸收不良": "malabsorption celiac",
 "口腔": "oral", "唾液腺": "salivary", "牙": "tooth dental odontogenic",
}


def toks(s):
    rest, ex = s, []
    for k in sorted(ZH2EN, key=len, reverse=True):
        if k in rest:
            ex.append(ZH2EN[k])
            rest = rest.replace(k, " ")
    extra = " ".join(ex)
    s = (s + " " + extra).lower()
    s = re.sub(r"[^a-z0-9\- ]", " ", s)
    return [t for t in s.replace("-", " ").split() if len(t) >= 3 and t not in STOP and not t.isdigit()]


def short_title(cap, num):
    t = re.sub(r"^Figure\s+\d+\.\d+\s*", "", cap).strip()
    # first sentence
    m = re.match(r"(.+?\.)(\s|$)", t)
    title = m.group(1) if m else t
    if len(title) < 12 and m:  # e.g. "(A)" fragments
        title = t[:140]
    if len(title) > 160:
        title = title[:157].rsplit(" ", 1)[0] + "…"
    return title.rstrip(".")


OVERRIDE = {"22.24": "子宮內膜癌", "22.25": "子宮內膜癌", "22.26": "子宮內膜癌", "22.20": "## 子宮",
            "12.26": "@gallery", "12.22": "@gallery"}
total_inline = total_gallery = 0
for fn in sorted(os.listdir(CONTENT)):
    m = re.match(r"chapter_(\d+)\.md$", fn)
    if not m:
        continue
    ch = int(m.group(1))
    path = os.path.join(CONTENT, fn)
    text = open(path, encoding="utf-8").read()
    # 1. remove empty legacy figure blocks (no <img>)
    text = re.sub(r"\n?<figure>\s*(?:(?!<img)[\s\S])*?</figure>\n?", "\n", text)
    jf = os.path.join(FIGS, f"ch{ch:02d}.json")
    if not os.path.exists(jf):
        open(path, "w", encoding="utf-8").write(text)
        continue
    figs = [f for f in json.load(open(jf)) if "file" in f]
    data = {}
    for f in figs:
        if f["num"] in data:
            continue
        data[f["num"]] = {"file": f["file"], "title": short_title(f["caption"], f["num"])}
    json.dump(data, open(os.path.join(DATA, f"ch{ch:02d}.json"), "w"), ensure_ascii=False, indent=1)

    placed = set(re.findall(r'{{<\s*fig\s+"([\d.]+)"\s*>}}', text))
    lines = text.split("\n")
    # sections: index of heading lines (## .. ####), excluding summary / intro
    heads = [i for i, l in enumerate(lines) if re.match(r"#{2,4} ", l)]
    sections = []
    for k, i in enumerate(heads):
        end = heads[k + 1] if k + 1 < len(heads) else len(lines)
        h = lines[i]
        if re.search(r"Summary|章節導讀|摘要|總整理", h):
            continue
        body = "\n".join(lines[i + 1:end])
        sections.append({"start": i, "end": end, "head": h, "ht": toks(h), "bt": toks(body)})
    df = collections.Counter()
    for s in sections:
        for t in set(s["ht"] + s["bt"]):
            df[t] += 1
    N = max(1, len(sections))

    def idf(t):
        return math.log(1 + N / (1 + df[t]))

    inserts = collections.defaultdict(list)
    gallery = []
    for num in sorted(data, key=lambda n: int(n.split(".")[1])):
        if num in placed:
            continue
        ov = OVERRIDE.get(num)
        if ov:
            tgt = next((s_ for s_ in sections if ov in s_["head"]), None)
            if tgt:
                inserts[tgt["end"]].append(num)
            else:
                gallery.append(num)
            continue
        cap_full = next(f["caption"] for f in figs if f["num"] == num)
        ct = set(toks(data[num]["title"]))
        ct_full = set(toks(cap_full[:400]))
        best, bs = None, 0.0
        for s in sections:
            hs = set(s["ht"])
            bsct = collections.Counter(s["bt"])
            score = sum(3 * idf(t) for t in ct if t in hs)
            score += sum(1.0 * idf(t) for t in ct if t in bsct and t not in hs)
            score += sum(0.3 * idf(t) for t in ct_full - ct if t in hs or t in bsct)
            # explicit figure reference in body text: legacy notes often cite Basic numbering - ignore
            if score > bs:
                best, bs = s, score
        if best is not None and (bs >= 3.0 and any(t in set(best["ht"]) for t in ct) or bs >= 6.0):
            inserts[best["end"]].append(num)
        else:
            gallery.append(num)
    out = []
    for i, l in enumerate(lines):
        if i in inserts:
            popped = []
            while out and out[-1].strip() in ("", "---"):
                popped.append(out.pop())
            out.append("")
            out.extend(f'{{{{< fig "{n}" >}}}}' for n in inserts[i])
            out.extend(reversed(popped))
            if not popped:
                out.append("")
        out.append(l)
    if len(lines) in inserts:
        out.append("")
        out.extend(f'{{{{< fig "{n}" >}}}}' for n in inserts[len(lines)])
    text = "\n".join(out)
    if gallery:
        text = text.rstrip() + "\n\n---\n\n## 原書圖片\n\n以下為本章其他原書圖片（依圖號排列）。\n\n" + \
            "\n".join(f'{{{{< fig "{n}" >}}}}' for n in gallery) + "\n"
    text = re.sub(r"\n{3,}", "\n\n", text)
    open(path, "w", encoding="utf-8").write(text)
    ni = sum(len(v) for v in inserts.values())
    total_inline += ni + len(placed)
    total_gallery += len(gallery)
    print(f"ch{ch:02d}: figs={len(data)} preplaced={len(placed)} inline={ni} gallery={len(gallery)}")
print("TOTAL inline", total_inline, "gallery", total_gallery)
