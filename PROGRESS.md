# Robbins & Cotran PBoD 精讀網站 — 進度紀錄

> 新對話接手時請先讀這份檔案。

## 目前狀態（2026-12-03 重整）

- **書本版本**：Robbins & Cotran *Pathologic Basis of Disease*, 10th ed.（Kumar, Abbas, Aster, 2020），共 29 章。
  原本網站是照 *Robbins Basic Pathology* 10e（24 章）排的，已改為 PBoD 29 章編號。
- **網址**：`/robkins/robkins/chapter_NN/`（NN = PBoD 章號，兩位數）。
  注意：舊網址的章號是 Basic 版，重整後同一網址可能對應到不同章節。
- **首頁**：依 11 個系統分組列出 29 章（分組設定在 `data/parts.yaml`），附全書搜尋（讀取 `index.json`）。
- **章節頁**：PaperMod 目錄（TOC）、上一章／全書目錄／下一章導覽。
- **原書圖片**：從章節 PDF 自動裁切 1,087 張圖（`static/images/chNN/fig_N_M.webp`），
  以 `{{< fig "N.M" >}}` shortcode 插入；圖說取原書圖說第一句（`data/figures/chNN.json`）。
  - 依圖說關鍵字自動對應到最相關的段落；對不到的放在各章最後的「原書圖片」區。
  - 自動裁切未抓到的圖：1.9、2.16、3.1、5.18、6.14、7.37、11.35、14.7、17.24、22.16、22.50、24.18、24.30、27.10（多為跨欄或特殊版面，需手動補）。

## 2026-12-08 整理

- 新增 `README.md`（目錄結構、各章寫作格式、建置、工具說明）。
- 29 章的 H2 統一為「English（中文）」雙語標題；第 20 章拿掉「1.」「2.1」等編號。
- 修正標題層級：第 7 章 H4 直接接在 H2 下（改 H3）；第 18 章 Alcoholic Liver Disease／NAFLD、第 21 章 BPH／前列腺癌降為所屬 H2 底下的 H3。
- 移除舊版 Basic 的表號（Table 11.1、16.x 等），改為 `**表：標題**`／`### 表：標題`。
- 修正亂碼兩處（第 12、15 章）、簡體字「种」、「睾」→「睪」，清理多餘空行。
- 把 302 張原本堆在各章末「原書圖片」區的圖，人工對照圖說放進對應段落；剩 159 張因筆記尚無該主題而留在原處，清單見 `docs/unplaced-figures.md`（可當作補寫優先順序的參考）。
- 第 17 章新增「Colonic Polyps and Neoplastic Disease（結腸息肉與腫瘤）」：hyperplastic／inflammatory／hamartomatous polyps（juvenile、Peutz-Jeghers、Cowden、Cronkhite-Canada）、adenoma、sessile serrated lesion、FAP／Lynch、大腸直腸癌兩大路徑、肛門管腫瘤，並放入 13 張原書圖（17.41–17.54）；17.42 SRUS 從消化性潰瘍段移到發炎性息肉。全書「潰瘤」錯字改為「潰瘍」。
- 已無待歸位圖片的章節（03、05、07、08、14、16、19、29）移除了「原書圖片」區。
- 第 17 章補完：Ménétrier／Zollinger-Ellison、胃 NET／GIST、Meckel／Hirschsprung、感染性腸炎、乙狀結腸憩室病；本章圖片已全部歸位。
- 第 15 章新增 sarcoidosis／hypersensitivity pneumonitis、肺栓塞／肺高壓／肺泡出血、肺部感染（細菌、病毒、院內、吸入、地方性黴菌、免疫不全）、肺移植、肺癌／類癌／轉移瘤、胸膜積液／孤立性纖維瘤／間皮瘤；本章圖片已全部歸位。
- 第 28 章新增 prion diseases、multiple sclerosis、神經退化性疾病（Alzheimer、FTLD、Parkinson、MSA、Huntington、ALS）、leukodystrophies、thiamine／B12 缺乏與酒精中毒，CNS 腫瘤補 medulloblastoma、PCNSL、meningioma、轉移瘤；本章圖片已全部歸位。
- 第 20 章新增急性腎小管損傷、尿酸腎病變、腎動脈狹窄／粥狀栓塞／瀰漫性皮質壞死、尿路阻塞與結石、腎細胞癌與腎盂泌尿上皮癌；本章圖片已全部歸位。
- 第 11 章新增血管炎（大／中／小血管、ANCA、Buerger）、雷諾現象、靜脈與淋巴管疾病、血管腫瘤（hemangioma、bacillary angiomatosis、Kaposi、angiosarcoma）、血管介入病理；本章圖片已全部歸位。
- 第 25 章補上原本空白的命名一節（臨床與組織名詞表），新增魚鱗癬、表皮鬆解性水皰症／紫質症、脂漏性角化症與附屬器腫瘤、黑色素細胞痣、dermatofibroma／DFSP、mycosis fungoides／mastocytosis；本章圖片已全部歸位。
- 第 26 章新增副甲狀腺機能亢進（brown tumor）、腎性骨病變、骨壞死、aneurysmal bone cyst／nonossifying fibroma／fibrous dysplasia、痛風與假痛風、橫紋肌肉瘤；本章圖片已全部歸位。
- 第 1 章新增細胞訊息傳遞（受體種類）、生長因子表、細胞外基質與膠原合成、細胞週期與檢查點、組織增殖能力分類、幹細胞；本章圖片已全部歸位。
- 第 9 章新增氣候變遷、毒物暴露與 xenobiotic 代謝、空氣汙染、吸菸、成癮藥物（cocaine、opioids、amphetamines、大麻）；本章圖片已全部歸位。
- 第 13 章新增 PV／ET／PMF 比較、Langerhans cell histiocytosis、脾臟（結構、脾腫大、梗塞、無脾）；本章圖片已全部歸位。
- 第 10 章新增先天代謝異常與其他遺傳疾病（PKU、galactosemia、cystic fibrosis），遺傳機制與第 5 章互相參照；本章圖片已全部歸位。
- 第 22 章新增女性生殖道感染與 PID、陰道（含 sarcoma botryoides）、子宮頸發炎與息肉；原本誤放在「外陰腫瘤」下的子宮頸癌移到新的 Cervix 節；本章圖片已全部歸位。
- 第 21 章新增陰莖（尿道下裂／上裂、Bowen disease、鱗狀細胞癌）、膀胱先天異常（外翻、臍尿管）、尿道疾病，並刪除重複的「Summary: 膀胱」標題；本章圖片已全部歸位。
- 第 18 章新增肝內結石、膽道發育異常（von Meyenburg、先天性肝纖維化、Caroli）、妊娠相關肝病（子癲前症／HELLP、妊娠急性脂肪肝、妊娠肝內膽汁淤積）；本章圖片已全部歸位。
- 最後一批：第 2 章病理性鈣化、第 4 章充血與鬱血、第 6 章類澱粉沉積症、第 12 章人工瓣膜（並放入 12.22、12.26）、第 23 章男性乳房疾病、第 24 章顱咽管瘤、第 27 章周邊神經鞘腫瘤與 NF1／NF2。全書 1,087 張圖已全部放進正文，各章不再有「原書圖片」區。

## 2026-12-08 第二輪：有圖沒文字與偏薄章節

已補：ch08（細菌感染各論等）、ch23（乳房，重寫）、ch22（女性生殖道，重寫）、ch24（內分泌，重寫）、ch27（周邊神經與肌肉，重寫）、ch13（反應性病變、HLH、毛細胞白血病、邊緣區與 T／NK 淋巴瘤、胸腺）、ch06（Sjögren、硬皮症、IgG4、HIV／AIDS、GVHD）。

第二批（PR fill-text-gaps-2）已補：ch19、ch10、ch02（細胞損傷機轉）、ch03（發炎型態與全身效應）、ch04（栓塞各論、DIC）、ch21（睪丸發炎與扭轉、膀胱腫瘤分級）、ch14（其他溶血、紅血球增多、血小板功能、輸血）、ch26（關節疾病重寫、滑膜肉瘤）。

第三批（PR fill-text-gaps-3）已補：ch17（食道、胃、腸道前半與 IBD、闌尾重寫）、ch18（肝臟前半與腫瘤重寫）、ch28（CNS 前半與腫瘤重寫）、ch05（染色體疾病與分子診斷）、ch09（營養不良、維生素、物理與職業傷害）、ch25（SJS／TEN、脂膜炎等）、ch07（命名、轉移、流行病學、副腫瘤、腫瘤標記）。

ch12 心臟原本內容已相當完整（約 100 KB），本輪未改動。第二輪檢查全部完成；下一步建議對照原書 PDF 抽查新寫內容的數字與分類。

## 章節對照（Basic 24 章 → PBoD 29 章）

| PBoD | 來源 |
|---|---|
| 01–04 | Basic 01–04 |
| 05 Genetic Disorders | Basic 07 前半（遺傳） |
| 06 Immune | Basic 05 |
| 07 Neoplasia | Basic 06 |
| 08 Infectious | Basic 09 |
| 09 Environmental & Nutritional | Basic 08 |
| 10 Infancy & Childhood | Basic 07 後半（兒科） |
| 11 Blood Vessels / 12 Heart | Basic 10 / 11 |
| 13 WBC, Lymph Nodes… | Basic 12（白血球、淋巴瘤、漿細胞） |
| 14 RBC & Bleeding | Basic 12（紅血球、止血） |
| 15 Lung | Basic 13 |
| 16 Head & Neck | Basic 15 口腔部分 + **新寫**：全身疾病口腔表現、上呼吸道、耳、頸部、唾液腺補充（Warthin、adenoid cystic、acinic cell） |
| 17 GI | Basic 15 食道以後 |
| 18 Liver / 19 Pancreas / 20 Kidney / 21 LUT & Male | Basic 16 / 17 / 14 / 18 |
| 22 Female Genital / 23 Breast | Basic 19 拆開 |
| 24 Endocrine / 25 Skin / 26 Bones / 27 Nerve & Muscle / 28 CNS | Basic 20 / 24 / 21 / 22 / 23 |
| 29 Eye | **新寫**（依 PBoD 原文整理） |

## 已完成的修正

- 簡體字轉繁體（約 360 字，如 动脉→動脈、子宫→子宮、潰瘒→潰瘍）。
- 修正明顯錯誤：「牛肉過敏」→ 食慾不振、「免疫球蛋LIGHT chain」→ 免疫球蛋白 light chain、「Myitis」→ Myocarditis、XIST「cloaking」→ 包覆（coating）。
- 修正中文標點旁的粗體（`**…）**中文` 無法顯示的問題）。
- 移除舊版指向 Basic 圖號的空白 `<figure>` 與「(Fig. 15.5A)」等失效引用。
- 移除其他網站遺留的 layout（anesthesia、Huppert、Tintinalli 搜尋頁）。

## 待辦：內容涵蓋缺口

> 2026-12-08 更新：下表是補寫前的估計。依「每張原書圖都有對應段落」的標準，17 章已補寫（見上方紀錄），所有圖片都已歸位。下一步可依下表剩下的主題或對照原書章首目錄，繼續補細節，並把新內容與原書 PDF 核對。

既有筆記是依 Basic 版寫的，PBoD 內容多出不少。下表是用原書章首目錄英文標題與筆記自動比對的粗估
（中文為主的章節會被低估，僅供排序參考）：

| 章 | 原書目錄條目 | 粗估涵蓋率 | 筆記中可能缺少的主題（自動比對，僅供參考） |
|---|---|---|---|
| 01 | 13 | ~46% | Proteasomes、Transcription Factors、Growth Factors and Receptors、Extracellular Matrix、Maintaining Cell Populations、Signal Transduction Pathways |
| 02 | 60 | ~73% | Introduction to Pathology、Stress and Noxious Stimuli、Chemical Agents and Drugs、Oxygen-Derived Free Radicals、Generation of Free Radicals、Removal of Free Radicals、Pathologic Effects of Free Radicals、Disturbance in Calcium Homeostasis、Cholesterol and Cholesterol Esters、Exogenous Pigments、Endogenous Pigments、Patterns of Tissue Necrosis、Chemical (Toxic) Injury、Differentiation … |
| 03 | 59 | ~69% | Historical Highlights、Changes in Vascular Flow and Caliber、Offending Agent、Deposition、Steps in Scar Formation、Deposition of Connective Tissue、Morphologic Features、Mechanisms、Factors That Influence Tissue Repair、Healing of Skin Wounds、Fibrosis in Parenchymal Organs、Excessive Scarring |
| 04 | 28 | ~89% | Lymphatic Obstruction、Hyperemia and Congestion、Platelets |
| 05 | 57 | ~75% | Proteins That Regulate Cell Growth、Autosomes、Other Trisomies、Pseudohermaphroditism、Laboratory Considerations、Fluorescence In Situ Hybridization (FISH)、Cytogenomic Array Technology、Bioinformatics、Future Applications |
| 06 | 77 | ~66% | The Normal Immune Response、Substances、Display and Recognition of Antigens、Development of Allergies、Cellular Dysfunction、Inflammatory Myopathies、Mixed Connective Tissue Disease、Vasculitides、IgG4-Related Disease、Methods of Increasing Graft Survival、Principles、Role of Susceptibility Genes、Primary Immunodeficiencies、Secondary Immunodeficiencies … |
| 07 | 56 | ~57% | Benign Tumors、Malignant Tumors、Mixed Tumors、Malignant Neoplasms、Pathways of Spread、The Global Impact of Cancer、Environmental Factors、Conditions、Alterations、Invasion of Extracellular Matrix、Colonization、Antitumor Effector Mechanisms、Epigenetic Changes、Direct-Acting Carcinogens … |
| 08 | 67 | ~39% | Routes of Entry of Microbes、Host Damage by Microbes、Suppurative (Purulent) Inflammation、Cytopathic-Cytoproliferative Reaction、Chronic Inflammation and Scarring、Acute (Transient) Infections、West Nile Virus Infections、Viral Hemorrhagic Fever、Cytomegalovirus (CMV) Infections、Chlamydial Infections、Chronic Productive Infections、Transforming Viral Infections、Cryptococcosis、Pneumocystis Infections … |
| 09 | 29 | ~34% | Air Pollution、Outdoor Air Pollution、Indoor Air Pollution、Metals as Environmental Pollutants、Exposures、Effects of Tobacco、Drugs of Abuse、Drug Reactions)、Anticoagulants、Menopausal Hormone Therapy、Oral Contraceptives、Aspirin (Acetylsalicylic Acid)、Opioids and Opiates、Amphetamines and Related Drugs … |
| 10 | 33 | ~64% | Phenylketonuria、Galactosemia、Cystic Fibrosis (Mucoviscidosis)、Hemangioma、Teratomas、Genetic and Environmental Modifiers、Maternal Abnormalities |
| 11 | 48 | ~52% | Arteriosclerosis、Vasculitis、Noninfectious Vasculitis、Phlebothrombosis、Lymphangitis and Lymphedema、Immune Complex–Associated Vasculitis、Antineutrophil Cytoplasmic Antibodies、Giant Cell (Temporal) Arteritis、Takayasu Arteritis、Polyarteritis Nodosa (PAN)、Kawasaki Disease、Microscopic Polyangiitis、Granulomatosis With Polyangiitis (GPA)、Churg-Strauss Syndrome … |
| 12 | 70 | ~41% | Conduction System、Blood Supply、Effects of Aging on the Heart、Left-to-Right Shunts、Atrial Septal Defect、Patent Foramen Ovale、Ventricular Septal Defect、Patent Ductus Arteriosus、Right-to-Left Shunts、Tetralogy of Fallot、Transposition of the Great Arteries、Tricuspid Atresia、Obstructive Lesions、Pulmonary Stenosis and Atresia … |
| 13 | 58 | ~60% | Leukocytosis、Lymphadenitis、Acute Nonspecific Lymphadenitis、Chronic Nonspecific Lymphadenitis、Hemophagocytic Lymphohistiocytosis、Definitions and Classifications、Marginal Zone Lymphomas、Mycosis Fungoides/Sézary Syndrome、Solitary Osseous Plasmacytoma、Polycythemia Vera、Essential Thrombocytosis、Primary Myelofibrosis、Langerhans Cell Histiocytosis、Splenomegaly … |
| 14 | 29 | ~83% | Other Forms of Marrow Failure、Polycythemia、Diatheses、Abnormalities |
| 15 | 76 | ~59% | Congenital Anomalies、Histiocytosis、Pulmonary Embolism and Infarction、Polyangiitis With Granulomatosis、Pneumonias、Complications of Therapies、Streptococcus pneumoniae、Haemophilus influenzae、Moraxella catarrhalis、Pseudomonas aeruginosa、Legionella pneumophila、Mycoplasma pneumoniae、Granulomatous Diseases、Community-Acquired Viral Pneumonia … |
| 16 | 46 | ~91% | Structures、Caries (Tooth Decay)、Fibrous Proliferative Lesions、Neoplasms |
| 17 | 101 | ~35% | Gastroschisis、Meckel Diverticulum、Pyloric Stenosis、Hirschsprung Disease、Hypertrophic Gastropathies、Lacerations、Chemical and Infectious Esophagitis、Adenocarcinoma、Complications、Helicobacter pylori Gastritis、Autoimmune Atrophic Gastritis、Uncommon Forms of Gastritis、Dysplasia、Ménétrier Disease … |
| 18 | 78 | ~60% | Mechanisms of Injury and Repair、Hepatocyte and Parenchymal Responses、Scar Formation and Regression、Bile Formation and Secretion、Hyperbilirubinemia、Hereditary Hyperbilirubinemia、Large Bile Duct Obstruction、Pregnancy、Preeclampsia and Eclampsia、Nodules and Tumors、Benign Neoplasms、Cavernous Hemangioma、Autoimmune Cholangiopathies、Primary Malignant Neoplasms … |
| 19 | 13 | ~85% | Pancreatoblastoma、Precursors to Pancreatic Cancer |
| 20 | 86 | ~59% | Structure of the Glomerulus、Hypercellularity、Circulating Immune Complexes、Mediators of Glomerular Injury、Tubular Injury and Interstitial Fibrosis、(Benign Familial Hematuria)、Systemic Diseases、Other Systemic Disorders、Acute Tubular Injury/Necrosis、Infection、Drugs and Toxins、Infection-Associated) Glomerulonephritis、Hypercalcemia and Nephrocalcinosis、Bile Cast Nephropathy … |
| 21 | 55 | ~44% | Congenital Anomalies、Sclerosing Retroperitoneal Fibrosis、Hypospadias and Epispadias、Benign Tumors and Tumor-Like Conditions、Testis and Epididymis、Gonadoblastoma、Acute and Chronic Cystitis、Special Forms of Cystitis、Benign Enlargement、Benign Prostatic Hyperplasia、Regressive Changes、Atrophy and Decreased Fertility、Other Epithelial Bladder Tumors、Inflammation and Infections … |
| 22 | 96 | ~26% | Herpes Simplex Virus、Pelvic Inflammatory Disease (PID)、Bartholin Cyst、Benign Exophytic Lesions、Squamous Neoplastic Lesions、Glandular Neoplastic Lesions、Papillary Hidradenoma、Extramammary Paget Disease、Developmental Anomalies、Neoplasms of the Vagina、Embryonal Rhabdomyosarcoma、Inflammations、Acute and Chronic Cervicitis、Endocervical Polyps … |
| 23 | 34 | ~15% | Disorders of Development、Milk Line Remnants、Accessory Axillary Breast Tissue、Congenital Nipple Inversion、Inflammatory Disorders、Acute Mastitis、Duct Ectasia、Fat Necrosis、Lymphocytic Lobulitis)、Granulomatous Mastitis、Gynecomastia、Incidence and Epidemiology、Risk Factors、Pathogenesis … |
| 24 | 84 | ~45% | Cretinism、Diffuse Nontoxic (Simple) Goiter、Multinodular Goiter、Medullary Carcinoma、Congenital Anomalies、Pseudohypoparathyroidism、Glucose Homeostasis、Regulation of Insulin Release、Pathogenesis of Type 1 Diabetes、Genetic Susceptibility、Environmental Factors、Mechanisms of β-Cell Destruction、Pathogenesis of Type 2 Diabetes、Genetic Factors … |
| 25 | 51 | ~43% | Melanocytes、Tumors of the Dermis、Dermatofibrosarcoma Protuberans、Inflammatory Blistering Disorders、Freckle (Ephelis)、Dysplastic Nevi、Fibroepithelial Polyp、Ichthyosis、Benign Epithelial Tumors、Mastocytosis、Maturation、Dermatoses、Adnexal (Appendage) Tumors、Epidermolysis Bullosa and Porphyria … |
| 26 | 80 | ~51% | Homeostasis and Remodeling、Transcription Factors、Ion Channels, and Transporters)、Degradation of Macromolecules、Mucopolysaccharidoses、Hyperparathyroidism、Renal Osteodystrophy、Paget Disease (Osteitis Deformans)、Fractures、Healing of Fractures、Skeletal Syphilis、Osteoblastoma、Cartilage-Forming Tumors、Crystal-Induced Arthritis … |
| 27 | 42 | ~67% | Neuronopathies、Malignancy、Neuromuscular Junction、Congenital Myasthenic Syndromes、Disorders Caused by Toxins、Myopathy (IMNM)、Diseases of Lipid or Glycogen Metabolism、Diagnosis of a Hypotonic Infant、Schwannomas、Neurofibromas |
| 28 | 121 | ~22% | Reactions of Neurons to Injury、Forebrain Anomalies、Posterior Fossa Anomalies、Syringomyelia and Hydromyelia、Skull Fractures、Concussion、Direct Parenchymal Injury、Traumatic Vascular Injury、Sequelae of Brain Trauma、Spinal Cord Injury、Cerebrovascular Disease、Hypoxia and Ischemia、Focal Cerebral Ischemia、Global Cerebral Hypoxia/Ischemia … |
| 29 | 53 | ~100% | — |

建議優先補：17 GI（先天異常、胃炎分類、腸道腫瘤）、22 女性生殖、23 乳房、28 CNS、11 血管炎、12 先天性心臟病。
寫法沿用第 16、29 章：中文精簡筆記、英文術語保留、表格整理、各節 Summary。

## 工具（`tools/`）

- `restructure.py`：Basic → PBoD 章節拆分（一次性）。
- `figures.py <pdf> <章號> <輸出圖檔夾> <輸出json>`：偵測圖說「Figure N.M」與圖形區域，用 pdftoppm 裁切成 WebP。
- `place_figs.py <content> <figs> <data>`：依關鍵字把圖插入段落，產生 `data/figures/chNN.json`（一次性；圖已手動調整，不要再整章重跑）。
- `fix_bold.py`：把 CommonMark 無法解析的中文粗體改成 `<strong>`。
- 章節 PDF 來源：使用者電腦 `~/Downloads/Robbins Pathology (2020)_chapters/`（未放進 repo）。

## 建置

- GitHub Actions：push 到 main 自動部署；PR 會跑 `hugo --panicOnWarning` 檢查（找不到圖會失敗）。
- 本機：`hugo server`（Hugo extended 0.146）。
