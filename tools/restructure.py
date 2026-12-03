#!/usr/bin/env python3
"""Restructure Robbins Basic (24 ch) notes into Robbins & Cotran PBoD 10e (29 ch)."""
import re, os, sys

SRC = "/home/claude/robkins/content/robkins"

TITLES = {
 1: "The Cell as a Unit of Health and Disease",
 2: "Cell Injury, Cell Death, and Adaptations",
 3: "Inflammation and Repair",
 4: "Hemodynamic Disorders, Thromboembolic Disease, and Shock",
 5: "Genetic Disorders",
 6: "Diseases of the Immune System",
 7: "Neoplasia",
 8: "Infectious Diseases",
 9: "Environmental and Nutritional Diseases",
 10: "Diseases of Infancy and Childhood",
 11: "Blood Vessels",
 12: "The Heart",
 13: "Diseases of White Blood Cells, Lymph Nodes, Spleen, and Thymus",
 14: "Red Blood Cell and Bleeding Disorders",
 15: "The Lung",
 16: "Head and Neck",
 17: "The Gastrointestinal Tract",
 18: "Liver and Gallbladder",
 19: "The Pancreas",
 20: "The Kidney",
 21: "The Lower Urinary Tract and Male Genital System",
 22: "The Female Genital Tract",
 23: "The Breast",
 24: "The Endocrine System",
 25: "The Skin",
 26: "Bones, Joints, and Soft Tissue Tumors",
 27: "Peripheral Nerves and Skeletal Muscles",
 28: "The Central Nervous System",
 29: "The Eye",
}
ZH = {
 1: "細胞：健康與疾病的基本單位", 2: "細胞傷害、細胞死亡與適應", 3: "發炎與修復",
 4: "血流動力異常、血栓栓塞與休克", 5: "遺傳疾病", 6: "免疫系統疾病", 7: "腫瘤",
 8: "感染性疾病", 9: "環境與營養疾病", 10: "嬰幼兒與兒童疾病", 11: "血管", 12: "心臟",
 13: "白血球、淋巴結、脾臟與胸腺疾病", 14: "紅血球與出血疾病", 15: "肺", 16: "頭頸部",
 17: "胃腸道", 18: "肝臟與膽囊", 19: "胰臟", 20: "腎臟", 21: "下泌尿道與男性生殖系統",
 22: "女性生殖道", 23: "乳房", 24: "內分泌系統", 25: "皮膚", 26: "骨、關節與軟組織腫瘤",
 27: "周邊神經與骨骼肌", 28: "中樞神經系統", 29: "眼",
}


def read(n):
    with open(f"{SRC}/Chapter_{n:02d}.md", encoding="utf-8") as f:
        text = f.read()
    # strip front matter
    m = re.match(r"^---\n.*?\n---\n", text, re.S)
    if m:
        text = text[m.end():]
    lines = text.split("\n")
    # drop leading H1 "# Chapter ..."
    lines = [l for l in lines if not re.match(r"^# Chapter\s*\d+", l)]
    return lines


def sections(lines):
    """Split body into (heading, [lines]) at '## ' level. heading None for preamble."""
    out, cur, buf = [], None, []
    for l in lines:
        if l.startswith("## "):
            out.append((cur, buf))
            cur, buf = l, [l]
        else:
            buf.append(l)
    out.append((cur, buf))
    return out


def body(lines):
    return "\n".join(lines).strip("\n")


def strip_intro(secs):
    """Return (intro_body_text, other_sections)."""
    intro, rest = None, []
    for h, b in secs:
        if h and "章節導讀" in h:
            intro = body(b[1:])
        elif h is None:
            continue
        else:
            rest.append((h, b))
    return intro, rest


def write(n, intro, content):
    fm = (
        "---\n"
        f'title: "Chapter {n:02d}: {TITLES[n]}"\n'
        f'zh_title: "{ZH[n]}"\n'
        f"chapter: {n}\n"
        f"weight: {n}\n"
        "ShowToc: true\n"
        "TocOpen: false\n"
        "---\n\n"
    )
    text = fm
    if intro:
        text += "## 章節導讀\n\n" + intro.strip() + "\n\n---\n\n"
    text += content.strip() + "\n"
    text = re.sub(r"(\n---\n)(\s*\n---\n)+", r"\1", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    with open(f"{OUT}/chapter_{n:02d}.md", "w", encoding="utf-8") as f:
        f.write(text)


def join(secs):
    return "\n".join(body(b) for _, b in secs)


OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

# direct 1:1 mappings  basic -> pbod
DIRECT = {1: 1, 2: 2, 3: 3, 4: 4, 5: 6, 6: 7, 8: 9, 9: 8, 10: 11, 11: 12,
          13: 15, 14: 20, 16: 18, 17: 19, 18: 21, 20: 24, 21: 26, 22: 27,
          23: 28, 24: 25}
for b, p in DIRECT.items():
    intro, rest = strip_intro(sections(read(b)))
    write(p, intro, join(rest))

# ---- Basic 07 -> PBoD 05 (genetics) + 10 (infancy & childhood)
intro, rest = strip_intro(sections(read(7)))
ped_start = next(i for i, (h, _) in enumerate(rest) if "Congenital Anomalies" in h)
ped_end = next(i for i, (h, _) in enumerate(rest) if "Molecular Diagnosis" in h)
gen = rest[:ped_start] + rest[ped_end:]
ped = rest[ped_start:ped_end]
write(5,
      "本章介紹遺傳疾病的分子基礎與分類：從單一基因突變（Mendelian disorders，如 Marfan syndrome、cystic fibrosis、lysosomal storage diseases）、多基因複雜疾病、染色體異常（Down syndrome、22q11.2 deletion、Klinefelter、Turner），到非典型遺傳模式（triplet repeat、mitochondrial inheritance、genomic imprinting），最後介紹分子診斷技術。",
      join(gen))
write(10,
      "本章聚焦於嬰幼兒與兒童特有的疾病：先天畸形的命名與致病時機、周產期感染、早產與胎兒生長遲滯、新生兒呼吸窘迫症候群（RDS）、壞死性腸炎（NEC）、嬰兒猝死症候群（SIDS）、胎兒水腫，以及兒童腫瘤（neuroblastoma、retinoblastoma、Wilms tumor）。理解發育關鍵期（timing）對病理變化的影響是本章核心。",
      join(ped))

# ---- Basic 12 -> PBoD 13 (WBC) + 14 (RBC & bleeding)
intro, rest = strip_intro(sections(read(12)))
red, white, summ = [], [], []
for h, b in rest:
    if "Red Cell" in h or "Hemostasis" in h:
        red.append((h, b))
    elif "Summary" in h:
        summ = b[1:]
    else:
        white.append((h, b))
rbc_kw = ["貧血", "溶血", "spherocytosis", "Sickle", "Thalassemia", "Megaloblastic", "Iron deficiency",
          "HIT", "Hemophilia", "DIC"]
s_red = [l for l in summ if l.startswith("- ") and any(k in l for k in rbc_kw) and "myeloma" not in l]
s_white = [l for l in summ if l.startswith("- ") and l not in s_red]
write(13,
      "本章介紹白血球與淋巴造血組織的疾病：非腫瘤性白血球疾病（leukopenia、neutropenia、反應性增生），以及骨髓與淋巴系統腫瘤——急性與慢性白血病（AML、ALL、CML、CLL）、骨髓分化不良症候群（MDS）、各類淋巴瘤（DLBCL、follicular、Burkitt、mantle cell、Hodgkin lymphoma）與漿細胞腫瘤（multiple myeloma、Waldenström macroglobulinemia）。",
      join(white) + "\n\n---\n\n## Summary\n\n" + "\n".join(s_white))
write(14,
      "本章介紹紅血球疾病與出血疾病。貧血依機轉分為失血、溶血（hereditary spherocytosis、sickle cell anemia、thalassemia、G6PD deficiency、PNH、免疫性溶血）與紅血球生成減少（iron deficiency、anemia of chronic disease、megaloblastic anemia、aplastic anemia）三大類；出血疾病則涵蓋止血機轉、凝血檢驗、血小板減少（ITP、HIT、TTP）、凝血因子缺乏（hemophilia、von Willebrand disease）與 DIC。",
      join(red) + "\n\n---\n\n## Summary\n\n" + "\n".join(s_red))

# ---- Basic 15 -> PBoD 16 (oral cavity part of head & neck) + 17 (GI)
intro, rest = strip_intro(sections(read(15)))
gi_start = next(i for i, (h, _) in enumerate(rest) if h.strip() == "## 食道")
oral, gi = rest[:gi_start], rest[gi_start:]
open(f"{OUT}/_ch16_oral.md", "w", encoding="utf-8").write(join(oral))
write(17,
      "本章依解剖位置介紹胃腸道疾病。食道：機械性與功能性阻塞（atresia、achalasia）、食道靜脈曲張、食道炎（Mallory-Weiss、reflux esophagitis）與 Barrett esophagus（食道腺癌的癌前病變）。胃：急慢性胃炎、stress-related mucosal disease、peptic ulcer disease 與胃癌。腸道：發炎性腸道疾病（ulcerative colitis、Crohn disease）與吸收不良（celiac disease 等）。",
      join(gi))

# ---- Basic 19 -> PBoD 22 (female genital) + 23 (breast)
intro, rest = strip_intro(sections(read(19)))
br = next(i for i, (h, _) in enumerate(rest) if h.strip() == "## 乳腺")
fem, breast = rest[:br], rest[br:]
write(22,
      "本章依解剖位置介紹女性生殖道疾病：外陰（lichen sclerosus、lichen simplex chronicus、condyloma）、子宮頸（HPV 與 cervical neoplasia——高危險型 HPV 16/18 的 E6/E7 蛋白分別抑制 p53 與 RB）、子宮體（endometritis、endometriosis、endometrial hyperplasia 與 carcinoma、leiomyoma）、卵巢（囊腫、PCOS、上皮性／生殖細胞／性索-間質腫瘤）以及妊娠相關疾病（gestational trophoblastic disease）。",
      join(fem))
write(23,
      "本章介紹乳房疾病：乳房病灶的臨床表現、發炎性疾病、fibroadenoma 與 phyllodes tumor、良性上皮病變（nonproliferative vs proliferative disease 與乳癌風險），以及乳癌——依 ER/PR 與 HER2 status 分成的分子亞型、危險因子與預後。",
      join(breast))
print("done")
