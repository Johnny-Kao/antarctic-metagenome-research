# Antarctic Marine Metagenome — Research Master Plan

> **2026-12-26 工作方向更新：** 使用者確認先將已取得的全部資料逐 run 做廣域篩選，再依實際訊號選定深入研究的樣本；深度與棲地主要用於解釋與後續驗證，不作唯一的前置過濾。詳細狀態與限制見 [broad screening checkpoint](research/2026-12-26-broad-first-pass-screening.md)。既有下方狀態表部分為 2026-12-20 快照；目前 Release 盤點為 360 個 normalized SRA run（不等於 360 個獨立樣本），另有 FASTQ 資料尚須納入盤點。sketch 是抽樣摘要，不能將未匹配訊號等同新物種，也不能以未出現排除稀有物種。\n
> 專案的研究入口與持續更新的主計畫。所有新工作先讀本檔、最新 checkpoint，並核對 GitHub 即時狀態；過往記錄是歷史快照，不代表現況。
>
> 最後核對：2026-12-20（Asia/Tokyo）。本檔建立前的 main HEAD：`bd61ebd0f81110da33bdd1dbe10eb38ce0fd7bdb`。本檔自身的 commit 以 GitHub 當前紀錄為準，避免自我參照。
>
> 狀態：**Phase 1 來源核對 PARTIAL；34/34 normalized SRA 首次取得與獨立驗證 PASS；六個 MAG 品質試驗 PASS；新物種候選 NOT IDENTIFIED。**

## 1. 目標與研究問題

**主要目標：** 以公開的南極海洋宏基因體資料，找出並驗證過去未被辨識的細菌或古菌基因組候選；目標是支持至少一個通過預先登記量化門檻、並在獨立樣本重現的高可信新物種候選。本專案的核心是「補上前人盲點、找到先前沒被發現的訊號」，**不是指出或證明前人研究的錯誤**；重現既有結果只是為了界定「什麼已知」，據以辨識尚未被涵蓋的空白。

**野心層級：** 以高可信新物種候選（下節「高可信度候選類群」層）為主要目標；探索與方法檢驗是達成它的手段，不是終點。若最終資料不足以支持新物種，經驗證的負面結果仍為有效成果。

**可交付終點：** 本專案的最高產出是「**初步發現**：高可信新物種候選 ＋ 完整證據鏈」。正式物種命名需培養株／標本或正式分類提案程序，明列為 **out-of-scope／後續**。在投入多面向大規模資料前，先以已驗證資料做一次流程 **go/no-go 可行性試驗**（見 [discovery pipeline go/no-go pilot](research/2026-12-21-discovery-pipeline-gonogo-pilot-plan.md)）確認這條路可達終點，再擴大。

具體回答：

1. 整合後的南極海洋資料能支持哪些已知、未分類及可能屬新類群的細菌／古菌基因組訊號？
2. 哪些可驗證訊號落在既有研究、參考資料庫與品質門檻的涵蓋範圍之外（即「盲點」）？
3. 對有足夠序列證據的候選，能否排除污染、拼裝混合、已知物種變異及資料庫缺漏等替代解釋？
4. 高可信候選在獨立樣本、不同分析設定與最新參考資料下是否仍成立？

**研究定位：** 以 Song 等人的 dsMDAO 研究（186 MAG／25 樣本）作為資料與比較基準，並整合已取得的其他南極海域資料（ACE、Cao、Tara 085、SOTS、Ross 等）擴大搜尋空間。對基準研究既不預先接受也不預先否定，重點在互補地找出被漏掉的候選，而非審查其方法對錯。主要對象是能從資料重建基因組（MAG）的細菌和古菌；不將短 DNA 片段、未分類序列、基因功能預測或疑似病毒直接當作新物種。其他生物類群可作後續研究，須另訂方法。

### 搜尋策略：多面向資料整合（目前起點）

> 既然主目標是找到新物種，單一研究或單一棲地的涵蓋必然有限。本專案刻意橫跨多個面向收集公開資料，擴大「能被看見」的訊號範圍——這是目前工作的起點，也是本專案與「只重跑 Song」的根本差異。

刻意涵蓋的面向：

- **地理／海域：** Prydz Bay、西南極、羅斯海、威德爾海、環南極 ACE、亞南極 SOTS、Kerguelen、Tara 等。
- **棲地：** 海底沉積物、海水水柱、海冰、懸浮／下沉顆粒。
- **深度：** 表層至深層與海底。
- **顆粒分級：** ACE 0.2–3／3–200 µm、SOTS 沉降／懸浮配對等。
- **季節：** 夏季航次 vs. 冬季 SOTS。
- **證據層：** 原始 reads、作者 MAG、環境 metadata。

更廣的搜尋空間能提高捕捉被漏掉類群的機會，但**廣度本身不是結果**：不同來源的混合紀錄不等於獨立樣本，跨來源須先完成去重、可比性與獨立性核對（見 Phase 1 與第 6 節），才能用於新物種判定。比較以同棲地為主，其他面向作為互補與獨立檢驗，而非自動視為重複觀察。

### 成功的不同層次（主目標落在「高可信度候選類群」）

- **可重現的資料基礎：** 樣本、原始資料、方法及所有例外均可追溯。
- **可測試的候選訊號：** 有可重複定位的未知或未充分分類序列／基因組；尚未宣稱物種。
- **高可信度候選類群（★主要目標）：** 通過下節量化門檻（品質分層、新穎性訊號、reads 支持、獨立樣本重現），合理替代解釋逐項被檢查且排除；仍保留侷限。
- **正式新物種：** 需依適用的微生物分類及命名規則、標本或培養與其他證據要求個別核對；本專案目前不預設僅憑 MAG 即可正式命名，屬超出本專案範圍的後續步驟。
- **有效的負面結果：** 經驗證後候選不成立，或現有資料不足以判定，也是有效成果。

### 候選的操作型定義與量化門檻

> 以下為**預先登記（pre-registered）**門檻，執行前依實際資料類型、定序深度與當時 GTDB／MIMAG 標準定版並記錄版本。數值僅為篩選與分層依據，不是物種證明；任一單一指標達標都不足以單獨成立候選。

**「候選」的最小構成：** 從原始 reads 經組裝、binning 得到的細菌或古菌基因組（MAG），而非單一 contig、未分類 reads、基因功能預測或疑似病毒。

**品質分層（MIMAG 慣例，CheckM2 v1.1.0 估計）：**

- 最低納入（對齊 Song baseline）：completeness ≥ 50%，contamination < 10%。
- 高品質草圖（high-quality draft）：completeness ≥ 90%，contamination < 5%，且具 5S／16S／23S rRNA 與 ≥18 種 tRNA；此層才進入重點候選評估。

**新穎性訊號（需同時成立，非任一即可）：**

- 分類學：GTDB-Tk（定版 release）在屬或種層級為 unclassified，或落在無已知參考的分支。
- 全基因組相似度：對最近參考基因組 ANI < 95%（種界線），以 skani／fastANI 計算並記錄比對覆蓋範圍；覆蓋過低時標記 INCONCLUSIVE。
- 系統發育：在多標記樹上形成與已知類群分離、具支持值的分支。

**支持度與排除條件：**

- reads 回貼：原始 reads 回貼覆蓋廣度與深度達預設門檻，確認非拼裝假影。
- 重複觀察：在獨立樣本或獨立來源重複出現，區分「同資料演算法穩健」與「獨立樣本重現」。
- 排除替代解釋：污染、組裝混合／菌株混雜、低覆蓋、已存在資料庫或公開文獻匹配、水平基因轉移，逐項記錄支持與反對證據。

**判定輸出：** 每個候選給 SUPPORT／REJECT／INCONCLUSIVE，附完整證據鏈；正式物種命名另依微生物分類與命名規則個別核對。

## 2. 研究原則

1. **資料與解釋分開：** 原始 reads、樣本中繼資料、處理結果、推論各自保存來源與狀態。
2. **不將未知自動視為新物種：** 污染、低覆蓋、錯誤拼裝、基因轉移、已知物種的多樣性與參考資料庫不完整都是競爭解釋。
3. **不只看留下的資料：** 記錄被過濾、未分類、未被組裝及未通過門檻的資料；依法與可行性保存或留下可重建清單。
4. **保留方法分歧：** 原方法、替代方法與不同門檻應能並排比較。更換工具或使用 AI 不等於自動提高真實性。
5. **事先定義假設與反證：** 每項重要分析記錄觀察、機制、替代解釋、對照、反證條件、預期決策和未完成限制。
6. **不以作者動機作推論：** 評估實際資料、方法與結論，不猜測研究者意圖。
7. **重現與獨立驗證分開：** 同一資料不同演算法的一致性只是穩健性；獨立採樣或外部資料提供不同層次的支持。

## 3. 範圍、來源及目前狀態

| 項目 | 目前狀態 | 證據／位置 |
|---|---|---|
| 研究倉庫 | DONE；Public、獨立倉庫 | [GitHub](https://github.com/Johnny-Kao/antarctic-metagenome-research) |
| 研究基礎論文 | 已取得全文供審查；完整實際執行腳本尚未取得 | [Song et al., DOI 10.1099/mgen.0.001847](https://doi.org/10.1099/mgen.0.001847) |
| 原作者基因組與功能註釋 | 五個原始 release 壓縮檔已下載、比對 SHA-256，並鏡像 | [source release](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/source-dsmdao-v1)；[成功 run](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50465540610) |
| MAG 內容 | 已解析 186 個非空 FASTA 並記錄 contig 數、長度、N50、GC 和 SHA-256；未評估完整度、污染或分類 | [盤點結果](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/baseline-mag-inventory-v1)；品質 NOT TESTED |
| 原始定序 reads | 34/34 normalized SRA 首次取得、獨立重組及驗證 PASS；ENA FASTQ 1/50 首次取得，其餘 49 檔批次執行中 | [SRA 清單](data/manifests/normalized-sra-releases-20261220.tsv)；[獨立驗證](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50531078675) |
| 原始資料規模 | ENA 登記壓縮 FASTQ 合計約 184.76 GB（十進位）；不是已下載大小，不含工作檔 | [acquisition checkpoint](research/2026-12-19-acquisition-checkpoint.md) |
| 样本與 run 的關係 | 9 組海水 run 的原始檔名分別標 R1/R2、每組 read count 相同；各自登記為 PAIRED experiment，全部共用一個廣義 BioSample | metadata 強烈支持配對；FASTQ 讀段 ID／順序尚未驗證 |
| 新物種或候選 | 未執行分析；尚無候選 | NOT IDENTIFIED |

**來源清單：**

- 新增的 3 個 Prydz Bay run： [PRJNA1267735 ENA manifest](data/manifests/PRJNA1267735-ena-filereport.tsv)。
- 原研究列出的 13 個公開沉積物 run： [PRJNA573088 ENA manifest](data/manifests/PRJNA573088-ena-filereport.tsv)。
- 原研究列出的 18 個公開海水 run： [PRJNA588686 selected-runs ENA manifest](data/manifests/PRJNA588686-selected-runs-ena-filereport.tsv)。
- 最新恢復紀錄：[ENA FASTQ bounded-range retry](research/2026-12-20-ena-fastq-ranged-retry.md)；原 SRA 與 CheckM2 結果見 [checkpoint](research/2026-12-20-sra-verification-and-checkm2.md)。讀取時必須重新核對 workflow 即時狀態。
- 最新資料來源與布局審查：[Phase 1 audit](research/2026-12-19-phase1-source-layout-audit.md)。三批完整 layout 清單見 data/manifests/*layout-20261219.tsv；注意兩個海水 run 的 R1/R2 關係仍需實際 FASTQ 驗證。
- 第一輪觀察與原始假設：[initial investigation](research/2026-12-19-initial-investigation.md)。該檔是建立當日的歷史快照；其中「尚未下載基因組」已被本節和 acquisition checkpoint 更新。
- 官方 BioProject、ENA 的來源紀錄及原文表格必須交叉核對；manifest 是查得的 metadata，不是已取得的資料檔。

## 4. 研究階段與完成條件

### Phase 0 — 建立計畫與可恢復狀態

**目的：** 固定研究目標與決策方式，避免上下文遺失。

- 本主計畫作為入口；現有 checkpoint、資料清單、workflow 連結不重做。
- 每次更新進度時核對 main HEAD、release、執行中的 Actions 與資料完整性。
- **完成條件：** 本文件提交並由 GitHub 回讀驗證；未開始的項目明確標示。

### Phase 1 — 資料來源與採樣關係核對

**目的：** 建立可靠的 sample → library → experiment → run → file 對應。

- 逐一交叉核對論文、ENA／NCBI、原始資料研究及可得的採樣資訊。
- 確認 25 個論文樣本與列出的 34 個 run 的對應、sequencing layout、地點、深度、介質、日期、來源與缺失值。
- 特別檢查海水兩 run 之間的關係，不根據連號、論文表格或 BioSample 名稱猜測。
- 核對公開資料的取用、再分發條件、引用方式與原始研究；記錄 accessions、URL、原始檔名、大小及 checksum。
- **完成條件：** 對每個樣本有可追溯的 manifest；不明項明確記為 UNKNOWN，且已判斷是否會阻擋相應分析。

### Phase 2 — 原始資料取得與完整性

**目的：** 取得可實際計算、可以驗證的資料，而非只有連結。

- 實際檢查現有原作者 MAG 壓縮檔、補充表格和可公開取得的資訊；核對內容與論文數量。
- 對原始 FASTQ 設計可恢復、逐檔核驗的下載流程；核對 ENA 提供的原始 MD5，另記研究複製品的 SHA-256、檔案大小及日期。
- 使用者要求資料保存於 GitHub；評估 Release 分片及可用儲存，記錄分片順序、各分片 checksum、重組指令與重組後對來源 checksum 的驗證。GitHub Release 單資產須小於 2 GiB；普通 Git 不接收超過 100 MiB 的檔案。
- 對 184.76 GB 採逐批取得、核對、記錄與保存；不以計畫中的分片、臨時 runner 檔案或來源連結冒充持久取得。對外部資料再分發依其來源條件辦理。
- **完成條件：** 每個已宣稱取得的檔案都有下載結果、原始 checksum 驗證及持久位置；全量完成另逐一核對 34 個 run。任何缺檔保留 PARTIAL 清單。
- **停止條件：** checksum 不符、來源權限不明、儲存空間不足、資料身份無法確定或驗證失敗；保留錯誤與可恢復點，不默認成功。

### Phase 3 — 原研究方法與 Baseline

**目的：** 確定原作者做了什麼、哪些結果可重現、哪些步驟只能近似。

- 紀錄採樣、前處理、去污染、組裝、binning、品質判斷、去重、分類、功能註釋、統計流程與版本／參數／參考資料庫。
- 明確標示 Trimmomatic、fastp/Cutadapt、BMTagger 描述的順序與依據尚待核實；PHASTER／PhiSpy 描述差異待釐清。
- 論文的 86.28 million 與 72.00 million 平均數，若單位及範圍相同，比例約 83.45%，而文中亦列 95.15%；需先查定義和逐樣本紀錄，不能直接推論流程錯誤。
- 在可重現資訊足夠時建立 baseline；取得不到精確腳本或資料庫時標示 **近似重現**，不能宣稱完全重現。
- 比對原作者報告與可驗證結果：reads 數、過濾率、組裝、MAG 數與品質、分類及遺失項。
- **完成條件：** 方法缺口表和可重現／不可重現結果表；每個比較提供條件與來源。

### Phase 4 — 方法敏感度與未知訊號

**目的：** 評估選擇如何改變可見訊號，避免只檢查最後入選的 MAG。

- 先建立假設與對照，再有針對性地比較品質過濾、去污染參考、樣本獨立組裝與合適情況下的聯合組裝、binning、去重及分類。
- 為避免將相近但不同的菌株錯拼，不對所有樣本盲目合併；需要預先定義分組與污染／混合檢查。
- 比較已分類、未分類、未組裝和未達品質門檻的資料。保留排除理由與可再現的中間結果或索引。
- 對每一組方法記錄來源版本、命令、樣本、reads 支持、完整度／污染的估計方法、差異、代價和失敗結果。
- **完成條件：** 針對預先提出的假設給出 SUPPORTED / WEAKENED / INCONCLUSIVE，並記錄何種結果會改變判斷。更多 MAG 數量本身不算成功。

### Phase 5 — 候選類群篩選與獨立檢驗

**目的：** 從未分類訊號中找出最值得投入的候選，而非預先承諾有新物種。

- 建立候選 ID、樣本與組裝來源、序列和品質摘要、參考資料庫日期／版本、最近親與比對覆蓋範圍。
- 在適用時以全基因組相似度、系統發育、多工具品質估計、reads 回貼與跨樣本覆蓋檢查候選；門檻依資料類型與現行文獻／標準事先定義，不將單一數值視為物種證明。
- 評估污染、組裝混合、菌株差異、低覆蓋、已存在資料庫／公開文獻與水平基因轉移。對每一項記錄支持與反對證據。
- 區分同一資料的算法穩健性、獨立公開樣本的重複觀察、以及新採樣或培養等外部驗證。
- **完成條件：** 每個候選有 SUPPORT / REJECT / INCONCLUSIVE 及完整證據鏈；必要的額外樣本或實驗明確標記 NOT TESTED。

### Phase 6 — 研究結論與下一步

**目的：** 提供可以由別人檢查的結果，而非強行宣稱發現。

- 彙整可靠候選、尚未分類的訊號、負結果、方法敏感度及資料侷限。
- 判斷是否需要分類專家、作者交流、額外樣本、培養、實驗，並逐項說明目的及未完成部分。
- 保留可重現環境、輸入 checksum、程式版本、結果索引和研究紀錄。公開研究倉庫的工作不等於授權發送 email、對外留言、正式發表或命名；依使用者明確指示行動。
- **完成條件：** 所有結論可追溯至原始資料與驗證；沒有將假設、預測或 MAG 直接升格為正式新物種。

## 5. 假設登記與決策規格

### H1 — 不同前處理可能改變未知訊號的保留

- **觀察：** 原文對過濾工具及其順序的描述需釐清。
- **假設：** 對同一資料使用可辯護的替代過濾，可能保留更多可驗證的真實微生物訊號。
- **競爭解釋：** 多出的讀段可能是污染、低品質或重複序列；方法敘述不清也可能只是文字問題。
- **反證／弱化：** 額外序列無法得到品質、樣本分布或獨立來源支持，或差異對可靠候選無影響。
- **狀態：** NOT TESTED。

### H2 — 不同組裝與 binning 可能改善候選恢復

- **觀察：** 論文逐樣本組裝並篩選 MAG。
- **假設：** 對適合的樣本與方法，可能得到原流程未恢復或更完整的有效基因組。
- **競爭解釋：** 新 bin 可能只是重複、污染或相近菌株混合；低定序覆蓋也可能使改善不可行。
- **反證／弱化：** 新結果無獨立 reads 支持、無法通過品質或參考比對，或沒有可解釋增益。
- **狀態：** NOT TESTED。

### H3 — 部分未知訊號可能屬於先前未充分辨識的類群

- **觀察：** 參考資料庫與已組裝結果均非完整生命目錄。
- **假設：** 某些受原始資料支持的序列／MAG，經最新資料庫及親緣分析後仍可能屬未充分辨識類群。
- **競爭解釋：** 已知類群資料不足、序列錯誤、污染、拼裝失誤或已有公開基因組／文獻。
- **反證／弱化：** 與既有紀錄一致，或來源與品質不足以排除上述解釋。
- **狀態：** NOT TESTED；尚無候選。

## 6. 運行、資料管理與安全邊界

- **計算：** GitHub Actions 或適當的隔離遠端環境；不在使用者 M5 Mac 執行測試、組裝、benchmark 或大量資料處理，除非另有明確授權。
- **儲存：** GitHub 追蹤主計畫、manifest、程式、版本與研究紀錄；大檔依 Phase 2 的 Release／分片設計處理。若平台、配額、權限或資料使用條件無法支持，明確記為 BLOCKED，保留可重啟的中間狀態，不虛稱取得。
- **資源：** 每項大規模作業前確認輸入大小、工作碟、記憶體、計算環境、下載／儲存限制、重試與成本；避免未經授權使用付費資源。資源不足只限制執行，不能用來推論生物學結果。
- **版本：** 固定程式、容器、參考資料庫與來源版本；公開結果寫明執行日期和適用範圍。
- **資料權利與歸屬：** 保留原作者、原始論文、原始來源、license 和 checksum；不把重用資料說成自己採集。缺乏再分發依據時先記錄並核查。
- **發現與歸因：** 對已被作者或其他資料庫報告的 MAG 不稱「我們新發現」；先查已有文獻、同義分類及資料庫。即使資料庫未匹配，也不是物種不存在的證明。
- **AI：** 可輔助文獻整理、程式、分類與假設提出；所有重要輸出須由原始證據、可重現分析或適當專業／實驗驗證，不以 AI 自信程度作證據。

## 7. 研究紀錄與續接方式

### 真實狀態來源

- 本檔：研究目標、階段、當前決策與下一步的主要入口。
- `research/`：按日期保留工作紀錄、假設、實驗、失敗、結果及 checkpoint。
- `data/manifests/`：來源 accession、樣本映射、檔案位置、校驗值與取得狀態。
- `.github/workflows/`：已提交的受控工作流程；每次執行須記錄 run URL 和被執行的 commit。
- GitHub Releases／適當 artifact：資料檔或結果的實際位置、來源及 checksum；不可把臨時 artifact 說成永久保存。

### 每次開始／恢復

1. 讀取本檔與最新 checkpoint；取得 repo、branch、HEAD、release、Actions 當前狀態。
2. 確認使用者最新指示、已授權工作與未完成步驟；比對來源及文件版本。
3. 從最早未完成且有依賴關係的工作恢復；不重複已完成的下載或計算。
4. 重要實驗前寫下假設、對照、反證、輸入、環境與完成條件。
5. 更新可驗證結果；如有改變，以新 checkpoint 追記並同步本檔的目前狀態。

### 每個 checkpoint 至少記錄

日期／時間與時區；repo、branch、HEAD；階段與目標；來源及輸入 checksum；執行環境與工具版本；指令或 workflow/run URL；已完成、失敗、未執行和阻礙；主要觀察與競爭解釋；資料及結果實際位置；限制和具體下一步。歷史紀錄不回填為事後已知狀態。

## 8. 當前狀態與推進步驟

### 執行路線圖（S0–S6）

> 從目前狀態到可檢驗結論的具體序列。每步列：輸入 → 動作（含擬定工具／門檻，執行前定版並記錄版本）→ 完成條件 → 現況。工具版本為**提案**，須在執行前於 workflow 固定（pin digest）並於 release 記錄。計算一律在 GitHub Actions 或隔離遠端環境，不在本機 M5。S2–S6 在 S0／S1 收尾前維持 HOLD；物種分析不得在最終樣本集與流程定版前開始。

**S0 — 資料取得收尾與獨立驗證（Phase 2，IN PROGRESS）**

- 輸入：Song 34 SRA（已驗證）、Song ENA FASTQ 50 檔、Tara 085 六檔、SOTS 18＋1 檔。
- 動作：完成所有在途下載；每檔通過來源 MD5 ＋ gzip 完整性 ＋ 上傳分片 digest；再對已發布 release 做一次「獨立重新下載 → 重組 → SHA-256」驗證。
- 完成條件：每個宣稱取得的檔案有來源 checksum 驗證、持久 release 位置與獨立重組驗證；缺檔保留 PARTIAL 清單。
- 現況：Song 餘 SRR33709164_1、SRR10156268_1 retry 中；SOTS ENA／NCBI 批次執行中；獨立重組驗證多數 PENDING。以即時 Actions／Releases 為準。

**S1 — Phase 1 收尾：定版最終比較樣本集（BLOCKED items 待解）**

- 輸入：9 列 first-comparison-shortlist（Cao A3／A5、Tara 085）＋ ACE、SOTS、Ross 候選。
- 動作：解決三個已知衝突後才可納入——Cao A4 讀數反轉（HOLD）、Ross 16S PRJNA593264 metadata 衝突（HOLD）、ACE underway 事件配對僅時間空間近似（非同一水樣）；逐樣本補上日期、cast、深度、分級、控制／空白樣本與配對讀段結構。
- 完成條件：每個入選樣本有可追溯 manifest，不明項標 UNKNOWN 且已判斷是否阻擋分析；產出「最終比較樣本集 v1」。
- 現況：shortlist 為 provisional；衝突未解；物種分析 HOLD。

**S1.5 — 發現流程 go/no-go 可行性試驗（NOT RUN；可與 S0／S1 並行）**

- 輸入：已驗證的 Song 34 normalized SRA 小子集（橫跨沉積物與海水）。
- 動作：在不等全量資料下，先跑一次完整 S2→S5 流程，看能否回收到通過品質＋新穎＋GUNC＋reads 支持、且污染已排除的候選。詳見 [discovery pipeline go/no-go pilot](research/2026-12-21-discovery-pipeline-gonogo-pilot-plan.md)。
- 判定：GO（≥1 候選過全門檻 → 擴大）／黃燈（訊號均卡污染或低覆蓋 → 先修流程）／NO-GO（無可評估 MAG 或全為已知 → 重評策略）。
- 現況：計畫已登記，執行待使用者指示。

**S2 — 定版分析流程並固定版本（Phase 3 前置，NOT STARTED）**

- 擬定工具鏈（執行前定版、pin digest、記錄命令）：QC fastp → 去宿主／去污染 → 逐樣本組裝 metaSPAdes 或 MEGAHIT → binning MetaBAT2 等多法 ＋ DAS Tool 共識 → 去重 dRep → 品質 CheckM2 1.1.0（已試驗通過）→ 分類 GTDB-Tk（定版 GTDB release）→ ANI skani／fastANI → 系統發育。
- 完成條件：可重現環境與參數表提交；小樣本 dry-run 通過。
- 現況：僅 CheckM2 六 MAG pilot 完成，其餘未選定。

**S3 — Baseline 重現（Phase 3，NOT STARTED）**

- 動作：以 Song 資料跑上述流程，與作者 186 MAG（90 沉積／96 水）、過濾率、組裝與分類比對；取不到精確腳本／資料庫處標「近似重現」。此步目的是界定「什麼已知」，不是審查對錯。
- 完成條件：方法缺口表 ＋ 可重現／不可重現結果表，每項附條件與來源。

**S4 — 方法敏感度與盲點搜尋（Phase 4，NOT STARTED）**

- 動作：依 H1–H3 預先登記假設，有對照地比較過濾、去污染、組裝、binning、去重、分類的選擇如何改變可見訊號；比較已分類／未分類／未組裝／未達門檻資料，鎖定落在既有涵蓋外的候選。
- 完成條件：每個假設給 SUPPORTED／WEAKENED／INCONCLUSIVE，並記錄何種結果會改變判斷；MAG 數量增加本身不算成功。

**S5 — 候選篩選與獨立檢驗（Phase 5，NOT STARTED；主目標在此落地）**

- 動作：以第 1 節量化門檻篩候選；逐項排除污染、混合、低覆蓋、已知匹配；在獨立公開樣本重複檢驗，爭取高可信新物種候選。
- 完成條件：每候選 SUPPORT／REJECT／INCONCLUSIVE ＋ 完整證據鏈；需額外樣本或實驗標 NOT TESTED。

**S6 — 結論與下一步（Phase 6，NOT STARTED）**

- 動作：彙整可靠候選、未分類訊號、負結果、方法敏感度與資料侷限；判斷是否需分類專家、作者交流、額外採樣或實驗。
- 完成條件：所有結論可追溯至原始資料與驗證；不將假設或 MAG 直接升格為正式新物種；對外行動依使用者明確指示。

### 詳細進度與即時狀態（歷史快照，以即時 Actions／Releases 為準）

**Phase 1／2：** 34 個 normalized SRA 均完成首次下載、上傳分片 digest 檢查，以及從 GitHub 獨立重新下載、重組、SHA-256 和 vdb-validate 驗證：[run 50531078675](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50531078675)。這些 SRA 不等於 ENA FASTQ；ENA FASTQ 共 50 個檔案，截至 2026-12-20 最新 readiness checkpoint，9 個首次取得、3 個批次任務失敗，其餘在執行或排隊；即時結果見 [run 50548477345](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50548477345)，須核對即時結果。獨立重組驗證見 [run 50548520482](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50548520482)。三組樣本僅比對前 10,000 組讀段標頭。作者補充表取得失敗，待尋找可用來源。

**Phase 3／5：** 作者 186 個 MAG 的描述性盤點完成；[六個 MAG 的 CheckM2 品質試驗](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50531273477)成功，三個內建控制符合預設容差。[結果與校驗資料](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/checkm2-six-mag-pilot-v1)和六個數值見 [checkpoint](research/2026-12-20-sra-verification-and-checkm2.md)。試驗估計不等於實驗驗證，也不判定物種；六個 MAG 並非代表性樣本。

下一步：依使用者指示先完成 [ACE／Palmer 資料準備與待確認事項](research/2026-12-20-ace-palmer-data-readiness.md)，釐清深水漏瓶與樣本關係、Palmer 採樣資料、參考基因組與品質控制；目前物種分析 HOLD，pilot 尚未最終選定；另核對 49 個 ENA FASTQ 批次任務與獨立重組驗證，處理缺檔及失敗；依 [資料適用性審查](research/2026-12-20-dataset-suitability-audit.md) 與 [ACE 生態梯度與研究假設框架](research/2026-12-20-ace-ecological-search-framework.md) 使用已取得的 [ACE 樣本與 run 對照表](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/ace-sample-crosswalk-v1)，核對 PRJEB83083 的深度、顆粒分級及環境 metadata，建立可檢驗對照；相關來源見 [DNA 資料清單](research/2026-12-20-antarctic-dna-data-discovery.md)；核對其他候選資料的重疊和代表性，先選小規模比較，再決定擴充；補齊原作者方法與表格，設計具日期和版本的分類比對與完整 MAG 品質評估。H1–H3 尚未測試，沒有已識別的新物種候選。


**2026-12-20 擴充樣本地圖：** 新增羅斯冰棚 9 筆及威德爾海 5 筆 metagenomic DNA 樣本／run／FASTQ 中繼資料，未下載原始讀段；確認 Song 13 個既有海底樣本分布與重複來源。羅斯深度基準與威德爾海一筆日期存在來源衝突，須保留標記。完整來源、限制與後續事項見 [Ross／Weddell checkpoint](research/2026-12-20-ross-weddell-sample-map-checkpoint.md)；物種分析仍 HOLD，其他來源與跨資料集去重仍 PARTIAL。


**2026-12-20 來源擴充最新 checkpoint：** [各來源樣本覆蓋、取得狀態與未解問題](research/2026-12-20-expanded-coverage-checkpoint.md)。已核對 Cao 原始採樣表 21 個南極樣本標籤與 42 runs，其中 9 組已屬 Song；A4 表層與 300 m 的論文與 ENA 讀段數呈現互換，標記 HOLD。Tara 085 有 5／90／790 m 候選但跨時間與位置。ACE 環境表 11 筆未匹配均確認為 underway 流通採樣，其他環境資料仍待找。已取 Cao 作者採樣及 MAG 表；原始讀段、全面去重和最終對照仍未完成，物種分析 HOLD。


**2026-12-20 最新資料處理：** 見 [ACE／Ross 資料核對及第一批候選](research/2026-12-20-metadata-reconciliation-and-first-shortlist.md)。ACE 11 筆 underway 樣本的船載環境候選已按時間對上並保存品質限制；Ross 16S 原論文所列資料庫之 runs 與 BioSample 地理屬性互相衝突，須暫緩使用；9 筆 DNA 包含各深度重複萃取。Tara 085 三個深度的 6 個候選 FASTQ 已啟動遠端下載與完整性檢查 [run 50603902825](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50603902825)，尚未完成；物種分析持續 HOLD。


**2026-12-20 樣本整合與顆粒配對：** [v2 樣本總表](https://github.com/Johnny-Kao/antarctic-metagenome-research/releases/tag/integrated-sample-catalog-v2) 收錄 334 筆不同單位的紀錄，非獨立樣本數或海域覆蓋百分比。另找到 SOTS 5 組懸浮／下沉顆粒配對的 DNA 中繼資料，適合檢驗顆粒差異，但屬亞南極；第 3 站一筆 ENA 未列 FASTQ，NCBI 有 normalized SRA 登記，尚未下載驗證。10 筆資料已進 [SOTS 清單](data/manifests/sots-sinking-suspended-ena-20261220.tsv)，v3 總表建置狀態、來源衝突及下載情形見 [最新 checkpoint](research/2026-12-20-metadata-reconciliation-and-first-shortlist.md)。持續完成資料核對及完整性確認，最終比較樣本尚未決定，物種分析 HOLD。


**2026-12-21 下載狀態與續接：** Tara 三組 run 的作者提交 6 個 FASTQ 已完成首次取得、ENA MD5／gzip 及上傳分片 digest 檢查，尚待獨立重新下載重組；ENA 生成 FASTQ 六個也已跨原始和重試批次完成。SOTS 九個 run 的 18 個 ENA FASTQ 已啟動 [run 50704646054](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50704646054)；另一個 SOTS run 已啟動 NCBI SRA [run 50704671784](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50704671784)。Song 剩餘兩個失敗 FASTQ 啟動 [retry 50704687843](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50704687843)；其他批次持續執行。狀態、限制和下一步見 [checkpoint](research/2026-12-20-metadata-reconciliation-and-first-shortlist.md)，完成與否以即時 Actions 和 Releases 為準。其他候選來源尚須逐項核對，物種分析 HOLD。


**2026-12-21 生物學先導試驗已啟動：** 依使用者指示，第一個樣本選定為 Song 的 Ross Sea 沉積物 WA.075／SRR10156263。預登記與工具 digest 見 [pilot 紀錄](research/2026-12-21-biological-pilot-stage-a-b.md)；[run 50736364334](https://github.com/Johnny-Kao/antarctic-metagenome-research/actions/runs/50736364334) 正在進行 SRA 核對、完整 reads 的 fastp 品質處理，成功後自動執行 MEGAHIT 組裝。開始時未取得過濾或組裝結果；以 live Actions 和 Release 為準。此為 S1.5 的第一個樣本和兩個步驟，非完整 go/no-go；後續 binning、品質、分類、新穎性、污染排除及獨立樣本均待執行。
