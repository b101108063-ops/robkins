---
title: "Chapter 08: Infectious Diseases"
description: "感染性疾病"
zh_title: "感染性疾病"
chapter: 8
weight: 8
ShowToc: true
TocOpen: false
---

## 章節導讀

本章系統性介紹感染性疾病的病理基礎。感染性疾病的臨床表現是病原體本身對組織的直接損傷與宿主免疫反應間接造成組織損傷兩者交互作用的結果。理解各類病原體的獨特結構、生活史與致病機制，是臨床診斷與治療的基石。病毒是最小的絕對細胞內寄生體，依賴宿主細胞的轉譯與複製機器；病毒與宿主細胞的受體互動決定了 viral tropism，並進一步影響臨床表現。細菌依據 Gram stain 分為陽性與陰性，決定了內毒素（LPS）與外毒素的不同致病途徑。真菌、原蟲與蠕蟲則各有複雜的生活史，常需一個以上的中間宿主。感染途徑決定了病原體侵入人體的方式，而病原體的免疫逃避機制（如抗原變異、抑制 phagolysosome fusion）則決定了感染的慢性化或潛伏化。本章的最後也探討了新興與再浮現傳染病的威脅，如 SARS、MERS、Zika 病毒等。

---

## General Principles of Microbial Pathogenesis（微生物致病通則）

### Classes of Human Pathogens（人類病原體分類）

人體病原體可分為六大類（從最小到最大）：

| 病原體類別 | 大小範圍 | 複製方式 | 代表疾病 |
|-----------|---------|---------|---------|
| **Prions（prion）** | <20 nm | 蛋白質錯誤折疊自我複製（無核酸） | Creutzfeldt-Jakob disease（CJD）、variant CJD、Bovine spongiform encephalopathy（BSE）|
| **Viruses（病毒）** | 20-400 nm | 絕對細胞內寄生（依賴宿主轉譯與複製機器） | Influenza、HIV/AIDS、Poliomyelitis、Herpes、HPV |
| **Bacteria（細菌）** | 0.2-15 μm | 細胞外或兼性細胞內 | Pneumonia、肺結核、敗血症、腦膜炎 |
| **Fungi（真菌）** | 2-200 μm | 兼性或絕對細胞內 | Candidiasis、Aspergillosis、Histoplasmosis、Coccidioidomycosis |
| **Protozoa（原蟲）** | 1-50 μm | 細胞外或細胞內 | 瘧疾（Plasmodium）、利什曼病（Leishmania）、錐蟲病（Trypanosoma）、阿米巴痢疾 |
| **Helminths（蠕蟲）** | 3 mm–10 m | 兼性或絕對細胞內 | 絲蟲病、旋毛蟲病、血吸蟲病、鉤蟲感染 |

{{< fig "8.2" >}}

### 病原體致病的共同原則

感染性疾病的發生需要三個要素：**傳染源（source）**、**傳播途徑（mode of transmission）**、與**易感宿主（susceptible host）**。

微生物致病的方式可分為三種主要機制：

1. **直接細胞損傷（Direct cell injury）**：病原體附著並進入宿主細胞，直接造成細胞死亡或功能障礙
2. **毒素或酶的分泌（Toxin/enzyme secretion）**：病原體在遠處產生毒性分子，殺死細胞或降解組織成分
3. **宿主免疫反應（Host immune response）**：針對病原體的免疫防禦在清除感染的同時，也造成附加的組織損傷（免疫病理學）

### Routes of Entry and Spread（感染途徑與散布方式）

#### 進入途徑

| 途徑 | 正常防禦機制 | 突破防禦的致病菌 |
|------|------------|---------------|
| **皮膚** | 完整表皮、低 pH、脂肪酸、normal flora | *S. aureus*（經毛囊、汗腺侵入）；黴菌（經角蛋白侵入）；寄生蟲幼蟲（血吸蟲 cercariae、鉤蟲幼蟲）|
| **呼吸道** | 黏液纖毛清除（mucociliary escalator）、alveolar macrophages、sIgA | *M. tuberculosis*（抵抗 alveolar macrophage 殺傷）；病毒（破坏纖毛上皮）；*Bordetella pertussis*（colonizes respiratory epithelium）|
| **胃腸道** | 胃酸（pH <2）、膽鹽、黏液層、normal gut flora、sIgA | *V. cholerae*（耐胃酸，大量繁殖）；*Shigella*（侵犯腸道上皮）；寄生蟲卵/囊體 |
| **泌尿生殖道** | 尿液沖洗（micturition）、低 pH（陰道）、正常的 lactobacilli | *E. coli*（泌尿道感染最常見）；*N. gonorrhoeae*；*Chlamydia trachomatis*|

{{< fig "8.1" >}}

#### 病原體的散布方式

| 方式 | 機制 | 代表病原 |
|------|------|---------|
| **直接擴散（Direct extension）** | 病原體產生溶解酶（hyaluronidase、collagenase、proteases）→組織間蔓延 | *S. aureus*（hyaluronidase→蜂窩組織炎）；*Clostridium perfringens*（lecithinase/α-toxin→ gas gangrene）|
| **淋巴/血行散布（Lymphatic/hematogenous spread）** | 進入淋巴系統或血液→遠處器官播散 | Poliovirus（viremia→CNS）；HBV（viremia→肝臟）；*M. tuberculosis*（經淋巴血行散布至全身）|
| **神經元軸突運輸（Neural spread）** | 病毒或毒素逆行或順行運輸沿軸突 | Rabies virus（逆行至CNS）；VZV（逆行至 dorsal root ganglion →潛伏，再活化為帶狀皰疹）；HSV（也可在神經節潛伏）|

{{< fig "8.11" >}}

### How Microorganisms Cause Disease（微生物如何致病）

#### 三種主要損傷機制

1. **直接細胞死亡**：病原體附著並進入宿主細胞，直接干擾細胞功能或破壞細胞結構，導致細胞死亡
2. **毒素或酶分泌**：外毒素在遠處殺死細胞或降解組織；內毒素（LPS）激活巨噬細胞與補體，產生全身性細胞激素風暴
3. **宿主免疫反應**：病原體引發的免疫反應在清除感染的同時，造成附加組織損傷——這是許多感染性疾病病理變化的核心

#### 免疫逃避機制

| 策略 | 機制 | 例子 |
|------|------|------|
| **抗原變異（Antigenic variation）** | 基因層面產生表面抗原結構變異 | HIV（高突變率→envelope glycoprotein 持續變異）；*N. gonorrhoeae*（pili 蛋白改變）；*Trypanosoma*（表面 VSG 蛋白切換）|
| **抗吞噬作用（Antiphagocytic mechanisms）** | 莢膜抑制吞噬；表面蛋白阻斷 opsonization | *S. pneumoniae*（莢膜）；*B. anthracis*（莢膜）|
| **阻斷 phagosome-lysosome fusion** | 在吞噬細胞記憶體活，不與 lysosome 融合 | *M. tuberculosis*（阻止 E丹D1 與 phagosome 融合）；*Legionella* |
| **干擾補體活化（Complement evasion）** | 表面蛋白抑制補體 cascade | *M. tuberculosis*（lipoarabinomannan）；*N. gonorrhoeae*（sialic acid 模擬）|
| **干擾 IFN 途徑（Interferon pathway disruption）** | 病毒產生 IFN 受體同源物或抑制 JAK/STAT 途徿 | Vaccinia virus（分泌 IFN-α/β 受體同源物）；HCV（抑制 STAT-1 phosphorylation）|
| **隱藏於免疫豁免區（Immune-privileged sites）** | 病毒在 CNS、眼部或睪丸等免疫抑制微環境中存活 | HSV 在 dorsal root ganglion 潛伏；CMV 在 monocyte/macrophage 中潛伏 |

### Viral Inclusions

某些病毒在感染細胞內複製時，病毒成分（核酸、蛋白質、顆粒）聚集形成肉眼可見的包涵體（inclusion bodies），具有診斷價值：

| 病毒 | 位置 | 形態 |
|------|------|------|
| **CMV** | 核內與細胞質內 | 大型嗜酸性（eosinophilic）核內包涵體；細胞質內嗜鹼性（basophilic）包涵體 |
| **Herpes viruses（HSV、VZV）** | 核內 | 大型嗜酸性包涵體，周圍有透明暈（cowdry type A body） |
| **Rabies virus** | 細胞質內 | Negri bodies——嗜酸性胞質內包涵體，常見於海馬迴與 Purkinje cells |
| **Smallpox（天花）** | 細胞質內 | Guarnieri bodies——嗜酸性胞質內包涵體 |

{{< fig "8.9" >}}
{{< fig "8.12" >}}

### Spectrum of Inflammatory Responses to Infection（感染的發炎反應型態）

| 感染類型 | 機制 | 代表疾病與預後 |
|---------|------|--------------|
| **短暫性感染（Acute infection）** | 病毒在免疫反應後被清除 | 普通感冒、流感；康復後通常無病毒殘留 |
| **持續性/潛伏性感染（Persistent/latent infection）** | 病毒持續低層次複製，或以非複製形式存在於組織中 | 慢性 HBV（可進展至肝硬化）；VZV 再活化導致帶狀皰疹（herpes zoster）|
| **腫瘤轉化（Tumor transformation）** | 病毒基因整合至宿主基因組，干擾細胞週期調控 | HPV（→宮頸鱗狀細胞癌）、EBV（→Burkitt lymphoma）|
| **年齡/免疫依賴性表現（Immunodependent expression）** | 免疫狀態決定疾病表現與嚴重度 | CMV 在先天性感染（智能障礙）與免疫抑制宿主（視網膜炎、肺炎）的表現截然不同 |

---

## Viral Infections（病毒感染）

{{< fig "8.3" >}}

### 病毒的致病機制

病毒是絕對細胞內寄生體（obligate intracellular parasite），完全依賴宿主細胞的轉譯與複製機器。疾病表現主要取決於 **viral tropism（病毒親組織性）**——病毒對特定組織與細胞類型的親和性。

**決定 Viral tropism 的因素：**

- **宿主細胞受體（Host cell receptor）**：病毒表面的 attachment proteins 必須與細胞表面的特定受體結合才能進入。例如，HIV 的 **CD4** 受體（主要見於 helper T cells、macrophages、dendritic cells），加上 co-receptors（CCR5 或 CXCR4）； influenza virus 結合呼吸道上皮細胞的 **sialic acid** 受體。

- **宿主細胞蛋白酶（Host cell proteases）**：某些病毒的 envelope glycoproteins 需要被宿主蛋白酶切割才能活化，決定了病毒是否能進入特定細胞。例如，influenza virus 的 HA glycoprotein 需要呼吸道上皮的 protease 切割才能活化。

- **轉錄因子特異性（Transcription factor specificity）**：病毒基因的啟動子需要宿主細胞的轉錄因子才能活化，因此只有特定組織細胞才能支持病毒複製。

**病毒複製造成細胞損傷的機制：**

1. **直接細胞病變效應（Direct cytopathic effect，CPE）**：病毒蛋白質直接干擾宿主細胞大分子合成或結構完整性。例如，HSV 產生 **ICP-34.5** 蛋白，抑制宿主 mRNA 的 cap-dependent translation；poliovirus 的 3C protease 切割 host cell transcription factors。

2. **免疫介導的細胞損傷（Immune-mediated cell injury）**：病毒抗原在感染細胞表面表達 → CD8⁺ cytotoxic T lymphocytes（CTLs）識別並殺死感染細胞。這是清除病毒感染的重要機制，但也造成組織損傷。

3. **轉化（Transformation）**：腫瘤病毒（oncogenic viruses）如 HPV、EBV 劫持細胞週期控制基因，使細胞不受控制地增殖。HPV 的 E6 蛋白降解 p53，E7 蛋白結合並抑制 Rb 蛋白。

### 臨床上重要的病毒群

| 病毒群 | 基因組 | 傳播途徑 | 代表疾病 | 腫瘤相關 |
|--------|-------|---------|---------|---------|
| **Picornavirus** | (+) ssRNA | Fecal-oral、respiratory | Poliomyelitis、普通感冒 | 無 |
| **Influenza virus** | (-) ssRNA | Respiratory | 流感 | 無 |
| **Paramyxovirus** | (-) ssRNA | Respiratory | 麻疹、腮腺炎、副流感 | 無 |
| **Rhabdovirus** | (-) ssRNA | Animal bite | 狂犬病 | 無 |
| **Filovirus** | (-) ssRNA | Contact | Ebola、Marburg | 無 |
| **Coronavirus** | (+) ssRNA | Respiratory | SARS、MERS、COVID-19 | 無 |
| **Hepatitis viruses** | DNA/RNA | Blood、sexual | 肝炎（A-E 型） | HBV、HCV（肝細胞癌）|
| **Herpesvirus** | dsDNA | Contact、sexual | 皰疹、VZV（帶狀皰疹）、CMV、EBV | EBV（Burkitt lymphoma、nasopharyngeal carcinoma）|
| **Papillomavirus** | dsDNA | Sexual、contact | 尖狀濕疣（condyloma）、宮頸癌 | **是**（HPV）|
| **Retrovirus** | ssRNA（→cDNA） | Blood、sexual、vertical | HIV/AIDS | HTLV-1（T-cell leukemia/lymphoma）|
| **Polyomavirus** | dsDNA | Respiratory、contact | PML（JC virus in 免疫抑制者） | BK virus（移植後腎病）|

### 重要病毒感染的形態學（Selected Viral Infections）

- **Measles（麻疹）**：paramyxovirus，飛沫傳播；發燒、咳嗽、結膜炎，口腔頰黏膜 **Koplik spots**，接著從頭向下擴散的斑丘疹；病毒造成暫時性免疫抑制 → 細菌性肺炎與中耳炎；淋巴組織與肺部可見**多核巨細胞（Warthin-Finkeldey cells）**，核內與胞質內包涵體；罕見併發 **SSPE**（亞急性硬化性全腦炎）
- **Herpes simplex virus（HSV-1、HSV-2）**：感染上皮造成**表皮內水泡**；被感染細胞**多核化**、核呈毛玻璃樣並有 **Cowdry type A 核內包涵體**（Tzanck smear）；之後潛伏於感覺神經節而反覆發作；HSV-1 為口唇皰疹與**散發性腦炎**（顳葉出血壞死）最常見原因
- **Varicella-zoster virus（VZV）**：初次感染為**水痘**（不同時期的皮疹同時存在）；潛伏於**背根神經節**，再活化為**帶狀皰疹**——沿皮節分布的疼痛水泡，神經節有發炎與神經元壞死，可留下**帶狀皰疹後神經痛**
- **Cytomegalovirus（CMV）**：感染細胞**巨大化**，核內有大型嗜鹼性包涵體並帶淡色暈（**貓頭鷹眼**），細胞質內也有小包涵體；先天感染（耳聾、智能障礙、脈絡膜視網膜炎）、移植與 AIDS 患者的肺炎、腸炎、視網膜炎
- **Epstein-Barr virus（EBV）**：**傳染性單核球增多症**——青少年發燒、咽炎、淋巴結與脾腫大；病毒感染 B 細胞（CD21），引發的 **CD8+ T 細胞**大量增生就是周邊血中的**非典型淋巴球**；脾臟腫大易破裂；EBV 與 Burkitt lymphoma、鼻咽癌、Hodgkin lymphoma、移植後淋巴增生症相關

{{< fig "8.5" >}}
{{< fig "8.7" >}}
{{< fig "8.10" >}}
{{< fig "8.13" >}}

---

## Bacterial Infections（細菌感染）

### 細胞壁結構與 Gram stain 分類

**Gram-positive bacteria：**
- 厚的 peptidoglycan 層（約 20-80 nm）
- 含 **teichoic acid**——連接 peptidoglycan 與細胞膜
- 染 Crystal violet 後不被脫色（保留藍紫色）

**Gram-negative bacteria：**
- 薄的 peptidoglycan 層（約 2-3 nm）
- 外膜（outer membrane）位於 peptidoglycan 外側，含：
  - **Lipopolysaccharide（LPS）**——含有 **Lipid A**（endotoxin 的毒性成分）與 O-antigen
  - **Porins**——允許小分子通過
- 染 Safranin 後呈粉紅色（被 Crystal violet 覆蓋但仍可見）

### 細菌的表面結構與功能

| 結構 | 化學組成 | 功能 |
|------|---------|------|
| **Flagella（鞭毛）** | 蛋白質（flagellin）| 旋轉運動（motility）；與致病性相關（趨化性、侵襲力）|
| **Pili / Fimbriae（菌毛）** | 蛋白質（pilin）| 附著於宿主細胞或細胞外基質；性菌毛（sex pilus）用於接合（conjugation）|
| **Capsule（莢膜）** | 多糖（少數為蛋白質）| 抑制吞噬（phagocytosis）；抗補體；幫助生物膜（biofilm）形成 |
| **S-layer** | 蛋白質 | 保護、附著 |

### 內毒素（Endotoxin）與外毒素（Exotoxin）

**內毒素（LPS / Lipid A）：**

- 為 **Gram-negative bacteria** 的外膜成分
- 毒性成分 Lipid A 激活 **TLR4**（toll-like receptor 4）→ 啟動 innate immunity
- 激活補體（C3a、C5a——anaphylatoxins，導致血管擴張與通透性增加）
- 誘導細胞激素釋放：**TNF-α、IL-1、IL-6**（導致發燒、低血壓、敗血症性休克）
- 劑量效應：高劑量→**septic shock、DIC、ARDS（急性呼吸窘迫症候群）**、multiple organ failure

**外毒素（Exotoxin）：**

| 類型 | 機制 | 代表疾病與病原 |
|------|------|--------------|
| **A-B toxins** | B subunit 結合細胞表面受體，A subunit 進入細胞發揮酶活性 | Anthrax（炭疽桿菌——edema factor 為 adenylate cyclase，導致組織水腫；lethal factor 為 metalloprotease，切割 MAPK kinases）；霍亂毒素（cholera toxin—— ADP-ribosylates Gs protein → 持續性 adenylate cyclase 活化 → 大量 cAMP → 腸道大量 Cl⁻ 與水分分泌→米湯樣腹瀉）；Pertussis toxin（百日咳—— ADP-ribosylates Gi protein → 持續性 adenylate cyclase 活化）|
| **超抗原（Superantigens）** | 不經 antigen presentation 直接結合 MHC II 與 T-cell receptor β chain → 大規模 T 細胞活化 → cytokine storm | Toxic shock syndrome toxin-1（TSST-1，*S. aureus*）；Streptococcal pyrogenic exotoxin（SPE，*S. pyogenes*）|
| **神經毒素（Neurotoxins）** | 干擾神經傳遞 | Botulinum toxin（*C. botulinum*）—— cleaves SNARE proteins → 阻斷 ACH release → 弛緩性癱瘓（flaccid paralysis）；Tetanus toxin（*C. tetani*）—— blocks inhibitory neurotransmitters（GABA、glycine）release → 痙攣性癱瘓（spastic paralysis）；|
| **Enterotoxins（腸道毒素）** | 影響胃腸道 | *S. aureus* enterotoxin（嘔吐——作用於嘔吐中樞）；*V. cholerae* enterotoxin（見前述）；*E. coli* heat-labile toxin（LT）—— similar mechanism to cholera toxin |

{{< fig "8.18" >}}

### 重要病原菌群

| 病原菌 | Gram | 特性 | 主要疾病 |
|--------|------|------|---------|
| ***Staphylococcus aureus*** | + | 凝固酶陽性、β-hemolytic、葡萄狀排列 | 皮膚感染、蜂窩組織炎、敗血症、毒素性休克、食物中毒 |
| ***Streptococcus pneumoniae*** | + | α或β溶血、膽鹽溶解、optichin 敏感 | 社區性肺炎、腦膜炎、中耳炎 |
| ***Streptococcus pyogenes*** (Group A) | + | β-hemolytic、BACTH positive | 咽炎、風濕熱（autoimmune）、腎小球腎炎、蜂窩組織炎 |
| ***Mycobacterium tuberculosis*** | Acid-fast | 需氧、緩慢生長、cell wall 含 mycolic acid | 肺結核、空洞型肺結核（cavitary TB）|
| ***Mycobacterium leprae*** | Acid-fast | 緩慢生長、低溫偏好（32-35°C）| 痲瘋（leprosy）——結核型（Th1 反應）與瘤型（Th2，反應）|
| ***Neisseria meningitidis*** | - | 雙球菌、氧化酶陽性 | 流行性腦膜炎 |
| ***Neisseria gonorrhoeae*** | - | 雙球菌、氧化酶陽性 | 淋病 |
| ***E. coli*** | - | 兼性厭氧、周鞭毛 | 泌尿道感染、腹瀉（EPEC、EHEC、ETEC、EAEC）、腦膜炎（新生兒）|
| ***Vibrio cholerae*** | - | 弧形、單鞭毛、鹼性蛋白腖中生長 | 霍亂（米湯樣腹瀉）|
| ***Helicobacter pylori*** | - | 螺旋形、多鞭毛、urease 強陽性 | 胃/十二指腸潰瘍、胃癌 |
| ***Clostridium difficile*** | + | 厭氧、spore-forming、產生 toxin A/B | 抗生素相關偽膜性結腸炎 |

### Gram-Positive Bacterial Infections（革蘭氏陽性菌感染）

**Staphylococcus aureus（金黃色葡萄球菌）**
- 化膿性感染的代表：**癤（furuncle）、癰（carbuncle）**、膿痂疹、傷口感染、骨髓炎、化膿性關節炎、**心內膜炎**（靜脈藥癮者右側瓣膜）、肺炎（尤其**流感後**）、敗血症
- 毒素媒介疾病：**燙傷樣皮膚症候群**（exfoliative toxin，切斷 desmoglein 1）、**毒性休克症候群**（TSST-1 超級抗原，大量 T 細胞活化）、**食物中毒**（預先形成的腸毒素，數小時內嘔吐）
- 毒力因子：表面蛋白（黏附）、**coagulase**、溶血素與殺白血球素、**protein A**（結合 IgG Fc 逃避吞噬）；MRSA 為 mecA 基因
- **形態學**：局部**膿瘍**——中央壞死與嗜中性白血球，周圍是發炎組織；肺部可形成膿瘍與膿胸

{{< fig "8.14" >}}
{{< fig "8.15" >}}

**Streptococcus（鏈球菌）**
- **Group A（S. pyogenes）**：咽炎、猩紅熱、**丹毒（erysipelas）**、膿痂疹、壞死性筋膜炎、鏈球菌毒性休克；感染後免疫併發症——**風濕熱**、**鏈球菌感染後腎絲球腎炎**
- **Group B（S. agalactiae）**：新生兒敗血症與腦膜炎
- **S. pneumoniae**：社區型肺炎、中耳炎、鼻竇炎、成人細菌性腦膜炎；莢膜是主要毒力因子
- **Viridans streptococci**：口腔常駐菌，**亞急性感染性心內膜炎**
- **丹毒形態學**：真皮**瀰漫性水腫**與嗜中性白血球浸潤，界線清楚、隆起的紅色斑塊，多在臉部或下肢；**不形成膿瘍**（與葡萄球菌不同）

{{< fig "8.16" >}}

**Diphtheria（白喉）**
- **Corynebacterium diphtheriae**；**外毒素**（由噬菌體攜帶的基因編碼）使 **EF-2** ADP-核糖化 → 抑制蛋白質合成
- 咽喉形成灰白色**偽膜**：壞死上皮、纖維素、嗜中性白血球與細菌組成，緊貼黏膜、剝除時出血；可延伸至氣管支氣管造成**窒息**
- 毒素經血流傷害**心肌**（心肌炎、心律不整）與**周邊神經**（脫髓鞘麻痺）
- 疫苗（類毒素）普及後已罕見

{{< fig "8.17" >}}

**Listeria monocytogenes**：汙染的乳製品、冷藏即食肉品；**孕婦**（羊膜絨毛膜炎、死產）、**新生兒**、老年與免疫抑制者的敗血症與**腦膜炎**；細胞內寄生，利用 actin 尾巴在細胞間移動。

**Anthrax（炭疽）**
- **Bacillus anthracis**：產孢的革蘭氏陽性大桿菌；來自動物製品或生物武器
- 三型：**皮膚型**（最常見，無痛黑色焦痂，周圍明顯水腫）、**吸入型**（縱膈淋巴結出血性壞死、縱膈腔增寬，致死率高）、腸胃型
- 毒素：**protective antigen** 協助進入細胞；**lethal factor**（切斷 MAPK kinase）與 **edema factor**（腺苷酸環化酶，cAMP 上升 → 水腫）
- 組織中可見大量細菌與出血性、水腫性壞死，發炎反應相對少

{{< fig "8.19" >}}

**Nocardia**：土壤中的需氧、**弱抗酸性**、**分枝絲狀**革蘭氏陽性菌；吸入後在免疫抑制者造成肺部化膿性病灶（膿瘍、空洞），常**散播至腦部**形成腦膿瘍。（Actinomyces 則為厭氧、非抗酸性，造成頭頸部瘻管與「**硫磺顆粒**」。）

{{< fig "8.20" >}}

### Gram-Negative Bacterial Infections（革蘭氏陰性菌感染）

**Neisseria**
- **N. meningitidis**：青少年與年輕成人的細菌性腦膜炎；**猛爆性腦膜炎球菌血症**造成 DIC、紫斑、休克，並可有**雙側腎上腺出血（Waterhouse-Friderichsen syndrome）**；補體（C5–C9）缺乏者易反覆感染
- **N. gonorrhoeae**：淋病（見第 21 章）

**Whooping Cough（百日咳）**
- **Bordetella pertussis**；細菌附著於呼吸道纖毛上皮
- **Pertussis toxin** 使 G 蛋白 ADP-核糖化 → 細胞內 cAMP 上升；造成**淋巴球增多**（淋巴球無法離開血流）
- 臨床：陣發性劇咳後出現吸氣「**whoop**」聲；嬰兒可出現呼吸暫停
- 組織學：細菌纏在支氣管上皮的**纖毛**之間，伴隨支氣管炎與細支氣管炎

{{< fig "8.21" >}}

**Pseudomonas aeruginosa**
- 伺機性病原：**囊狀纖維化**慢性肺部感染（生物膜、黏液型菌株）、**燒傷傷口**感染、院內肺炎、嗜中性白血球低下者敗血症、角膜炎、外耳炎（糖尿病者的惡性外耳炎）
- 綠色色素與葡萄味
- **形態學**：細菌**侵犯血管壁**（Pseudomonas 血管炎），在血管周圍形成藍紫色的細菌雲，引起血栓與**出血性梗塞**；皮膚出現**壞疽性臁瘡（ecthyma gangrenosum）**

{{< fig "8.22" >}}

**其他**：**Yersinia pestis**（鼠疫，跳蚤傳播；淋巴腺腫型、敗血型、肺炎型）；**Haemophilus ducreyi**（軟性下疳，**疼痛性**生殖器潰瘍）；**Klebsiella granulomatis**（腹股溝肉芽腫，巨噬細胞內 **Donovan bodies**）。

### Mycobacteria（分枝桿菌）

**Tuberculosis（結核病）**
- **Mycobacterium tuberculosis**：細長、**抗酸性**桿菌，細胞壁富含 mycolic acid；經**飛沫**傳播
- 全球最重要的傳染病死因之一；危險因子：**HIV**、糖尿病、營養不良、酒精、免疫抑制（含 TNF 抑制劑）、貧窮擁擠

**致病機轉**：
- 結核菌被肺泡巨噬細胞吞噬後，**阻止吞噬體與溶酶體融合**，在巨噬細胞內增殖（初期無有效免疫，可菌血症播散）
- 約 3 週後產生 **Th1 免疫反應**：樹突細胞呈現抗原 → Th1 分泌 **IFN-γ** → 活化巨噬細胞（產生 NO、ROS、自噬），並形成**上皮樣組織球**與**肉芽腫**
- 巨噬細胞分泌 **TNF** 招募單核球 → 肉芽腫形成；**TNF 抑制劑**治療會使潛伏感染再活化
- 這種免疫反應同時造成**乾酪性壞死**與組織破壞，並產生**過敏反應**（PPD 陽性）
- **潛伏感染**：絕大多數感染者控制住細菌而無症狀；免疫下降時再活化

{{< fig "8.23" >}}
{{< fig "8.24" >}}

**原發性結核（Primary TB）**：
- 初次感染者；細菌落在**下葉上部或上葉下部**的胸膜下 → **Ghon focus**（1–1.5 cm 灰白實質化病灶，中央乾酪性壞死）
- Ghon focus 加上**肺門淋巴結**病灶 = **Ghon complex**；癒合後纖維化、鈣化（**Ranke complex**）
- 多數無症狀；免疫不全者與幼兒可進展為**進行性原發性結核**

{{< fig "8.25" >}}

**續發性結核（Secondary TB）**：
- **再活化**（最常見）或再感染；病灶多在**肺尖**（氧分壓高）
- 已有免疫反應 → 病灶快速局限，但**乾酪性壞死與空洞**明顯；空洞侵蝕支氣管 → 痰中帶菌、傳染力高；侵蝕血管 → **咳血**
- 臨床：慢性咳嗽、低燒、**盜汗**、體重減輕

{{< fig "8.26" >}}
{{< fig "8.27" >}}

**散播型結核**：
- 經淋巴與血流播散 → **粟粒性結核（miliary TB）**：肺部或全身器官（肝、脾、骨髓、腎上腺、腦膜、腎臟）佈滿**小米大小**（約 2 mm）黃白色結節
- 肺外結核：**結核性腦膜炎**、**骨結核（Pott disease，脊椎）**、腸結核、腎結核、**淋巴結結核**（scrofula，頸部最常見）、腎上腺（Addison disease）

{{< fig "8.28" >}}

**Mycobacterium avium-intracellulare complex（MAC）**：
- 環境中的非結核分枝桿菌；<strong>AIDS 晚期（CD4 <50/μL）</strong>的播散性感染：發燒、體重減輕、腹瀉、肝脾與淋巴結腫大
- 組織中**泡沫狀巨噬細胞內充滿大量抗酸菌**，**幾乎沒有肉芽腫**（因 T 細胞免疫缺損）——可類似 Whipple disease
- 免疫正常者可造成慢性肺部感染（老年女性、既有肺病）

{{< fig "8.29" >}}

**Leprosy（痲瘋，Hansen disease）**
- **Mycobacterium leprae**：生長緩慢，偏好**低溫**（皮膚、周邊神經、上呼吸道、睪丸）；無法體外培養
- 臨床型態取決於宿主 **T 細胞反應**：
  - **Tuberculoid leprosy（結核樣型）**：**Th1** 反應強；少數界線清楚、**感覺喪失**的皮膚病灶；**神經周圍肉芽腫**破壞神經；細菌極少
  - **Lepromatous leprosy（瘤型）**：**Th2／無效反應**；<strong>泡沫狀巨噬細胞（lepra cells）</strong>內充滿大量細菌；皮膚瀰漫增厚與結節（**獅面**）、對稱性神經侵犯、睪丸萎縮；**傳染力高**
- 神經損傷 → 感覺喪失 → 反覆外傷、潰瘍與肢端變形

{{< fig "8.30" >}}
{{< fig "8.31" >}}

### Spirochetes（螺旋體）

**Syphilis（梅毒）**
- **Treponema pallidum**；性接觸或**經胎盤**傳播；無法體外培養，組織中需**銀染色**才看得到
- **基本病理變化**：<strong>增生性動脈內膜炎（endarteritis）</strong>合併**富含漿細胞**的血管周圍浸潤

{{< fig "8.32" >}}
{{< fig "8.33" >}}

| 分期 | 時間 | 表現 |
|---|---|---|
| **第一期** | 感染後約 3 週 | **硬性下疳（chancre）**：單一、**無痛**、邊緣硬實的潰瘍（陰莖、子宮頸、陰道壁、肛門）；局部淋巴結腫大；3–12 週自行癒合 |
| **第二期** | 2–10 週後 | 菌血症播散：**手掌腳掌**的紅褐色斑丘疹、**扁平濕疣（condyloma lata）**、口腔黏膜斑、全身淋巴結腫大；傳染力高；自行緩解後進入潛伏期 |
| **第三期** | 數年後（約 1/3 未治療者） | **心血管梅毒**：**主動脈炎**——**vasa vasorum 內膜炎** → 中膜瘢痕（**樹皮狀**主動脈內膜）→ **升主動脈瘤**、主動脈瓣閉鎖不全；**神經梅毒**：腦膜血管型、**脊髓癆（tabes dorsalis，後柱）**、全身性麻痺（general paresis）、**Argyll Robertson 瞳孔**；**梅毒瘤（gumma）**：肝、骨、皮膚的白灰色橡膠狀結節，中央凝固性壞死，周圍漿細胞與纖維化 |

- **先天性梅毒**：死產、**肝脾腫大**、肺部（**pneumonia alba**）；晚期表現有 **Hutchinson 牙齒**、間質性角膜炎、第 VIII 對腦神經耳聾、**馬鞍鼻**、**軍刀脛**
- 診斷：非特異性抗體（**VDRL、RPR**，可追蹤治療反應）與特異性抗體（FTA-ABS、TPPA）；治療後非特異性抗體下降

{{< fig "8.4" >}}
{{< fig "8.34" >}}
{{< fig "8.35" >}}

**Lyme disease（萊姆病）**
- **Borrelia burgdorferi**，由<strong>硬蜱（Ixodes）</strong>傳播；美國最常見的病媒傳染病
- **三期**：
  - **早期局部**：叮咬處**遊走性紅斑（erythema migrans）**——擴大的「靶狀」紅斑，伴發燒、淋巴結腫大
  - **早期播散**（數週至數月）：多處皮膚病灶、**顏面神經麻痺**、腦膜炎、**心臟傳導阻滯**、遊走性關節痛
  - **晚期**（數月至數年）：慢性**大關節炎**（尤其膝蓋），偶有腦病變
- 組織學：關節滑膜慢性增生與淋巴漿細胞浸潤，可見類似梅毒的血管內膜炎

{{< fig "8.36" >}}

### Anaerobic Bacteria（厭氧菌）

- **Clostridium** 是產孢的革蘭氏陽性厭氧桿菌：
  - **C. perfringens**：**氣性壞疽**（gas gangrene）——深部創傷或手術傷口；<strong>α 毒素（磷脂酶 C）</strong>破壞細胞膜與紅血球 → 肌肉快速壞死、組織內產氣（捻髮音）、溶血；組織中可見<strong>箱型（boxcar）</strong>革蘭氏陽性桿菌，發炎細胞反而稀少；也造成食物中毒
  - **C. tetani**：**破傷風**——tetanospasmin 阻止抑制性神經傳導物質（GABA、glycine）釋放 → 痙攣性麻痺、牙關緊閉、角弓反張
  - **C. botulinum**：**肉毒桿菌中毒**——毒素阻止 acetylcholine 釋放 → 下行性弛緩性麻痺
  - **C. difficile**：偽膜性大腸炎（見第 17 章）
- 其他厭氧菌（Bacteroides、Fusobacterium、Peptostreptococcus）常與需氧菌**混合感染**：吸入性肺炎與肺膿瘍、腹腔膿瘍、女性生殖道感染；分泌物惡臭

{{< fig "8.37" >}}

### Obligate Intracellular Bacteria（絕對細胞內寄生菌）

- **Chlamydia trachomatis**：
  - 血清型 D–K：**最常見的細菌性性傳染病**——尿道炎、子宮頸炎、PID（不孕、子宮外孕），新生兒結膜炎與肺炎
  - 血清型 L1–L3：**性病性淋巴肉芽腫**（腹股溝淋巴結化膿、星狀膿瘍）
  - 血清型 A–C：**砂眼**，全球可預防失明的重要原因
- **Rickettsia**：經節肢動物（蜱、蝨、蟎）傳播，主要感染**血管內皮細胞** → **血管炎**、出血性皮疹、水腫，嚴重時休克與多器官衰竭
  - **Typhus（斑疹傷寒）**：體蝨傳播（R. prowazekii）；皮疹從**軀幹向四肢**擴散；腦部可見**斑疹傷寒結節（typhus nodules）**——微血管周圍的小膠質細胞與 T 細胞聚集
  - **Rocky Mountain spotted fever（洛磯山斑疹熱）**：蜱傳播（R. rickettsii）；皮疹從**手腕腳踝**（含手掌腳掌）向軀幹擴散；血管壞死、血栓與出血較嚴重；可致非心因性肺水腫與休克
  - **Scrub typhus（恙蟲病，Orientia tsutsugamushi）**：**台灣常見**，恙蟎幼蟲叮咬處留下**焦痂（eschar）**
- **Ehrlichia 與 Anaplasma**：蜱傳播；感染**白血球**（Ehrlichia 為單核球，Anaplasma 為嗜中性白血球），在細胞質形成**桑椹狀包涵體（morulae）**；發燒、頭痛、白血球與血小板低下、肝指數上升

{{< fig "8.38" >}}
{{< fig "8.39" >}}
{{< fig "8.40" >}}

---

## Fungal Infections（真菌感染）

### 結構與分類

真菌是真核生物，細胞壁主要由 **β-glucans**、**chitin** 與 **mannosylated glycoproteins** 組成（與植物細胞壁的 cellulose 不同）。細胞膜含有 **ergosterol**（與動物細胞膜的 cholesterol 不同——這是 antifungal drugs 如 fluconazole、amphotericin B 的作用靶點）。

**生長形態：**
- **Yeast（酵母菌）**：單細胞，圓形或橢圓形，出芽繁殖（*Candida* 在某些條件下也可呈現）
- **Hyphae（菌絲）**：絲狀結構；可為 **septate（有隔）**（如 *Aspergillus*）或 **aseptate/nonseptate（無隔）**（如 *Mucor*、*Rhizopus*）
- **Conidia（分生孢子）**：無性孢子，由菌絲頂端或側面產生
- **Pseudohyphae**：出芽延伸但不完全分開，形成串珠狀（如 *Candida albicans*）

**兩大類感染性真菌：**

| 類別 | 特性 | 地理分布 | 代表病原 |
|------|------|---------|---------|
| **Endemic fungi（地方性真菌）** | 地理分布受限；健康宿主也可致病；感染後可慢性化 | 地區特定 | *Coccidioides immitis*（美國西南部）、*Histoplasma capsulatum*（Ohio River Valley）、*Blastomyces dermatitidis*（密西西比河流域）、*Paracoccidioides brasiliensis*（中南美）|
| **Opportunistic fungi（伺機性真菌）** | 無處不在；幾乎只在免疫抑制宿主引起疾病 | 全球分布 | *Candida* spp.（伺機性感染最常見）、*Aspergillus fumigatus*（invasive aspergillosis）、*Mucor/Rhizopus*（mucormycosis，常見於糖尿病酮酸中毒）、*Cryptococcus neoformans*（隱球菌腦膜炎，愛滋病指標疾病）|

**依形態學分類：**
- **Dimorphic fungi（二形性真菌）**：在組織內為酵母形（37°C），在環境中為黴菌形（室溫）。例如 *Histoplasma*、*Coccidioides*、*Blastomyces*。
- **Mucor/Rhizopus**：常見於糖尿病與免疫抑制者，表現為 rhinocerebral infection。

### 重要真菌感染（Selected Fungal Infections）

- **Candida**：最常見的伺機性黴菌；組織中同時有**酵母、假菌絲與真菌絲**；表淺型（鵝口瘡、陰道炎、皮膚皺摺處、尿布疹）最常見；**食道炎**提示細胞性免疫缺損（如 HIV）；侵襲性感染見於嗜中性白血球低下、中心靜脈導管、廣效抗生素使用者（心內膜炎、腎與肝脾膿瘍、眼內炎）
- **Cryptococcus neoformans**：鳥糞汙染的土壤；吸入後**最常侵犯腦膜**，是 **AIDS** 患者腦膜炎的重要原因；酵母外有厚**多醣莢膜**——**India ink**、**mucicarmine**（紅色）染色；腦中可在 Virchow-Robin 腔形成「**肥皂泡**」樣病灶，發炎反應少
- **Pneumocystis jirovecii**：**CD4 <200/μL** 的 AIDS 患者最常見的伺機性肺炎；肺泡內充滿**泡沫狀、嗜伊紅**的滲出物，**silver（GMS）染色**可見杯狀或壓扁的囊體；發燒、乾咳、低血氧；TMP-SMX 預防
- **Aspergillus**：**有隔、45° 銳角分枝**的菌絲；過敏型（過敏性支氣管肺麴菌症）、<strong>麴菌球（aspergilloma）</strong>長在既有空洞內、**侵襲性麴菌症**（嗜中性白血球低下者）——菌絲**侵犯血管**造成血栓與出血性梗塞，肺部出現「**靶狀**」病灶
- **Mucormycosis（Mucor、Rhizopus）**：**無隔或少隔、直角分枝**的寬大緞帶狀菌絲；危險因子為**糖尿病酮酸中毒**、嗜中性白血球低下、鐵過載；典型為**鼻腦型**——從鼻竇侵犯眼眶與腦部，菌絲**高度侵犯血管**造成梗塞與黑色壞死，致死率高

{{< fig "8.41" >}}
{{< fig "8.42" >}}
{{< fig "8.43" >}}
{{< fig "8.44" >}}
{{< fig "8.45" >}}

---

## Parasitic Infections（寄生蟲感染）

### Protozoal Infections（原蟲感染）

單細胞真核生物，是開發中國家疾病與死亡的主要原因，感染可分為腸道、血液/組織與細胞內三大類。

#### 重要原蟲性疾病

| 寄生蟲 | 疾病 | 致病機制與臨床特點 |
|--------|------|-----------------|
| ***Plasmodium* spp.（瘧原蟲）** | 瘧疾（Malaria）| 紅血球內繁殖→溶血；*P. falciparum* 感染可致 **腦瘧疾**（cytoadherence 於腦微血管內皮）、**黑水熱**（renal failure）、**孕婦流產**；週期性發冷發熱（tertian malaria P. vivax/ovale 每 48 小時；quartan malaria P. malariae 每 72 小時；*P. falciparum* 不規則發熱）|
| ***Leishmania donovani*** | 黑熱病（Visceral leishmaniasis / Kala-azar）| 細胞內寄生於巨噬細胞（可在網狀內皮系統中長期存活）→ 肝脾腫大、貧血、血小板減少、體重下降；診斷：骨髓穿刺可見 **amastigotes**（無鞭毛型）|
| ***Trypanosoma brucei*** | 非洲睡眠病（African trypanosomiasis）| 錐鞭毛蟲（trypomastigotes）在血液與淋巴系統繁殖→侵入 CNS（血腦屏障穿過）→腦膜腦炎（嗜睡、意識障礙、最終昏迷）；由 tsetse fly 傳播 |
| ***Entamoeba histolytica*** | 阿米巴痢疾（Amoebic dysentery）| 滋養體（trophozoite）侵入結腸黏膜→接觸性細胞毒性（pore-forming proteins、proteases）→結腸潰爛；可經血行散布至肝臟→**阿米巴肝膿瘍** |
| ***Giardia lamblia*** | 梨形蟲病（Giardiasis）| 滋養體吸附腸道上皮微絨毛→絨毛萎縮→吸收不良→脂肪痢（steatorrhea）與腹瀉；常見於旅遊者腹瀉 |
| ***Toxoplasma gondii*** | 弓蟲症（Toxoplasmosis）| 貓糞便中的 oocysts 或未煮熟的肉類中的 tissue cysts；免疫正常者通常無症狀或輕微淋巴結病；先天性感染（經胎盤）→脈絡膜視網膜炎、顱內鈣化、智能障礙；免疫抑制者（愛滋病）→腦炎（壞死性腦炎，*T. gondii* tachyzoites）|

**形態學重點**：
- **Malaria**：P. falciparum 感染的紅血球表面形成**突起（knobs）**，黏附在腦微血管內皮（cytoadherence）→ **腦性瘧疾**：腦微血管被感染紅血球塞滿，伴點狀出血（ring hemorrhages）；脾臟腫大、因瘧色素（hemozoin）而呈**灰黑色**
- **Babesia**：蜱傳播，紅血球內寄生；可見特徵性的**四分體「馬爾他十字」**；無脾者病情嚴重
- **Leishmania**：巨噬細胞內充滿 **amastigotes**；依種類分為內臟型、皮膚型、皮膚黏膜型
- **Trypanosomes**：非洲錐蟲（睡眠病）血液中可見細長的錐鞭毛蟲；美洲錐蟲（**Chagas disease**，T. cruzi）由錐蝽傳播，慢性期造成**心肌病變**與**巨食道、巨結腸**
- **Toxoplasma**：腦中可見充滿緩殖體（bradyzoites）的**組織囊體**，AIDS 患者呈多發環狀增強病灶

{{< fig "8.46" >}}
{{< fig "8.47" >}}
{{< fig "8.48" >}}
{{< fig "8.49" >}}
{{< fig "8.50" >}}
{{< fig "8.51" >}}

### Metazoal Infections（蠕蟲感染）

寄生蠕蟲是多細胞生物，具有複雜的生活史，在終宿主與一個或多個中間宿主之間交替。臨床表現與蟲體負荷（worm burden）直接相關。

#### 三大類蠕蟲

| 類別 | 橫截面形狀 | 代表寄生蟲 |
|------|-----------|---------|
| **Nematodes（線蟲）** | 圓形 | 蛔蟲（*Ascaris lumbricoides*）、鉤蟲（*Ancylostoma duodenale*、*Necator americanus*）、旋毛蟲（*Trichinella spiralis*）、蟯蟲（*Enterobius vermicularis*）、絲蟲（*Wuchereria bancrofti*）|
| **Cestodes（絛蟲）** | 扁形、分節 | 豬肉絛蟲（*Taenia solium*）、牛肉絛蟲（*Taenia saginata*）、棘球絛蟲（*Echinococcus granulosus*——包蟲囊腫）|
| **Trematodes（吸蟲）** | 扁形、葉狀 | 肝吸蟲（*Clonorchis sinensis*）、血吸蟲（*Schistosoma mansoni/japonicum*）|

#### 重要蠕蟲感染

**鉤蟲感染（Hookworm）：**
- 幼蟲經皮膚侵入（*Ancylostoma* 幼蟲也可經口感染）→ 幼蟲經血行至肺部，穿過肺泡至氣管，被吞嚥至腸道
- 成蟲附著於小腸黏膜吸血
- 臨床：腸道慢性失血→缺鐵性貧血；嚴重程度與蟲體負荷成正比
- 全球超過 5 億人感染，是開發中國家缺鐵性貧血的重要原因

**旋毛蟲病（Trichinosis）：**
- 食用未煮熟的豬肉（含有 *Trichinella spiralis* 的 encysted larvae）→ 腸道幼蟲釋出→成蟲在腸道發育
- 雌蟲產生幼蟲→幼蟲經血行散布至骨骼肌（選擇性侵犯血流豐富的肌肉，如 diaphragm、masseter、intercostals）
- 臨床：腸道症狀（腹瀉、腹痛）；肌肉症狀（肌肉痛、發燒、眶周水腫）；心肌、腦部侵犯（罕見但嚴重）
- 診斷：肌肉活檢（encysted larvae）；serology（ELISA）

**血吸蟲病（Schistosomiasis）：**
- 尾蚴（cercariae）經皮膚侵入（接觸污染水體）→ 幼蟲經血行散布
- *S. mansoni / S. japonicum*：成蟲位於 mesenteric venules；蟲卵沉積於腸道與肝臟（→ **periportal fibrosis / Symmers pipestem fibrosis**→ 門脈高壓）
- *S. haematobium*：成蟲位於膀胱靜脈叢；蟲卵沉積於膀胱壁（→ 血尿、膀胱纖維化、鱗狀細胞癌）
- 慢性炎症與纖維化是組織損傷的核心機制

{{< fig "8.6" >}}
{{< fig "8.52" >}}
{{< fig "8.53" >}}
{{< fig "8.54" >}}
{{< fig "8.55" >}}
{{< fig "8.56" >}}
{{< fig "8.57" >}}
{{< fig "8.58" >}}

---

## Emerging Infectious Diseases（新興傳染病）

### 新病原體的發現因素

- **檢測方法改善**：分子生物學與基因組學進步使新病原體得以識別（如 *H. pylori* 在 1980 年代才被培養並確認為胃潰瘍病因）
- **動物來源的人類病原體（Zoonoses）**：新興傳染病約 75% 來自動物。MERS CoV（2012，蝙蝠→駱駝→人）；SARS-CoV（2003，蝙蝠→果子狸→人）；HIV（猿免疫缺陷病毒 SIV 跨物種傳播）
- **微生物獲得毒力增強基因**：2011 年德國腸道出血性 *E. coli* O104:H4（獲得 Shiga toxin 基因與 EAEC 的黏附因子→造成溶血性尿毒症候群）
- **免疫抑制人群增加**：愛滋病流行、器官移植與免疫抑制藥物使用增加，暴露了原本無症狀或低病原性的伺機性病原體

### Zika 病毒的臨床表現

- **傳播途徑**：*Aedes* 蚊子叮咬（主要）；性接觸；輸血；垂直傳播（母胎傳播）
- **成人：** 大多數感染者無症狀或症狀輕微（發燒、皮疹、關節痛、結膜炎）；Guillain-Barré 症候群（自體免疫性神經脫髓鞘病）
- **胎兒/新生兒：** 孕婦感染→胎兒 **先天性小頭症（microcephaly）** 與 CNS 嚴重缺陷（brain atrophy、腦室擴大、視網膜病變）；與胎兒腦發育期間 neural progenitor cell 受到病毒直接損傷相關

{{< fig "8.8" >}}

---

## Summary

- 人類病原體分為六大類：prions、viruses、bacteria、fungi、protozoa、helminths；由小到大，由簡至繁
- 病毒通過 viral tropism（受體、蛋白酶、轉錄因子）、直接細胞病變效應、免疫損傷與轉化致病
- 病毒複製時產生的 inclusion bodies（CMV——核內與細胞質內；HSV/VZV——核內嗜酸性包涵體；Rabies——Negri bodies）具有診斷價值
- 細菌依 Gram stain 分類；內毒素（LPS）是 Gram-negative bacteria 的主要毒性成分，激活補體與細胞激素；外毒素分為 A-B toxins（霍亂毒素、炭疽毒素）、超抗原（TSST-1）、神經毒素（botulinum、tetanus toxins）
- 真菌分為 endemic（地理分布受限，健康宿主可致病）與 opportunistic（免疫抑制宿主專屬；*Candida*、*Aspergillus*、*Mucor*、*Cryptococcus*）；抗真菌藥物作用於 ergosterol 合成
- 原蟲與蠕蟲的生活史複雜，臨床表現與蟲體負荷相關；開發中國家負擔最重
- 感染途徑包括皮膚、呼吸道、胃腸道與泌尿生殖道；散布方式包括直接擴散、淋巴/血行散布與神經元軸突運輸
- 病原體通過 antigenic variation、抗吞噬、阻斷 phagolysosome fusion、干擾 IFN 等機制逃避宿主免疫
- 新興傳染病的出現與動物來源、檢測技術進步、免疫抑制增加密切相關
- 結核：Th1／IFN-γ 驅動肉芽腫與乾酪性壞死；原發性形成 Ghon complex，續發性在肺尖形成空洞，播散為粟粒性結核；MAC 在 AIDS 患者呈大量抗酸菌而無肉芽腫
- 痲瘋：結核樣型（Th1、少菌、神經周圍肉芽腫）與瘤型（大量菌的泡沫巨噬細胞、高傳染力）
- 梅毒：增生性動脈內膜炎加漿細胞；一期無痛下疳、二期手掌腳掌疹與扁平濕疣、三期主動脈炎／神經梅毒／梅毒瘤
- 氣性壞疽（C. perfringens α 毒素）、Pseudomonas 侵犯血管、Rickettsia 感染內皮造成血管炎；台灣常見恙蟲病焦痂
