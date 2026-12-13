# 段5 要約の入力（2026-11-12〜2026-12-12）

採用 86 件・未分類 94 件（前の期間 2026-10-13〜：採用 69 件）

## 書いてほしいもの
data/signals/summaries.json に次の形で。見出しから読み取れる範囲だけを書き、推測は「〜の可能性」と明記する。
**記事の内容だけを書く。** 収集先の追加・辞書の修正・件数の増減の理由など、制作作業のメモは書かない（画面に出るため）。特に「〇〇を足した（直した・調べた）が、〇〇だった」という、作業した側の行為を書いた文は書かない。
辞書に足す語の候補は data/signals/new_tags.csv（tag,themes,reason,example,status）に別に書き、toru の承認を受ける。

```json
{
  "period": {"from": "YYYY-MM-DD", "to": "YYYY-MM-DD"},
  "generated": "YYYY-MM-DD",
  "overall": "期間全体の動き（3〜5文）",
  "themes": {
    "T06": {"summary": "この大テーマの期間内の動き（1〜3文）", "points": [{"text": "注目記事の一言", "url": "元記事URL"}]}
  },
  "hypotheses": {
    "自動車": [{"pair": "T17 パワー半導体（デバイス）× 自動車（モジュール・システム）", "reason": "つながりそうな理由（研究だけ・上流だけのテーマなどから）", "evidence": [{"text": "根拠の記事", "url": "URL"}]}]
  },
  "quiet": {
    "T05": {"level": "全期間0件 | 期間0件", "note": "記事が無い理由の見立て（見落とし・辞書不足・発表が少ない分野など）", "candidates": ["収集先に足す候補の機関"]}
  }
}
```

## 大テーマごとの採用記事

### T11 AI演算・アクセラレータ（17件、前の期間 10件）
- 2026-12-12｜IEDM｜Addressing the AI Memory Bottleneck with PIM/PNM-Based Attention Disaggregation｜https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf#121f07dc91
- 2026-12-04｜富士通｜計算資源制約を打破するAIアーキテクチャ「Fujitsu Kozuchi PHOTON」とモデル変換技術でTransformerのLLMを10倍高速化｜https://global.fujitsu/ja-jp/pr/news/2026/12/04-02
- 2026-12-01｜NVIDIA｜NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX｜https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex
- 2026-11-30｜NVIDIA｜NVIDIA and Partners Power Israel’s AI Infrastructure Buildout｜https://nvidianews.nvidia.com/news/nvidia-and-partners-power-israels-ai-infrastructure-buildout
- 2026-11-28｜NIMS｜物質中の「波の揺らぎ」を読む単純な回路で、物理AI計算を高性能に — 磁性体で実証、少ない読み出し信号で従来を上回る計算性能を達成 —｜https://www.nims.go.jp/press/2026/11/202611280.html
- 2026-11-26｜キオクシア｜GPUとのダイレクトアクセスによってAIシステムの実効メモリ容量を拡張可能なSuper High IOPS SSD「KIOXIA GP2シリーズ」の開発について｜https://www.kioxia.com/ja-jp/business/news/2026/20261126-2.html
- 2026-11-23｜AMD｜Microsoft Running Workload Validation with AMD Helios Rackscale Solution｜https://newsroom.amd.com/news/microsoft-running-workload-validation-amd-helios-rackscale-solution/
- 2026-11-19｜AMD｜AMD and Unsloth Bring NPU Support to 100+ Agentic AI Applications｜https://newsroom.amd.com/news/amd-unsloth-bring-npu-support-agentic-ai-applications/
- 2026-11-18｜Preferred Networks｜PFN、MangoBoostとAI推論基盤の高速化に向け基本合意｜https://www.preferred.jp/ja/news/pr2026117
- 2026-11-17｜NVIDIA｜NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout｜https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout
- 2026-11-17｜AMD｜Neysa Scales AI Infrastructure in India with AMD Instinct MI350X GPUs on Tytan｜https://newsroom.amd.com/news/neysa-scales-ai-infrastructure-india/
- 2026-11-17｜AMD｜AMD Completes Acquisition of Taalas to Advance AI Inference Innovation｜https://newsroom.amd.com/news/amd-completes-acquisition-taalas-advance-ai-inference-innovation/
- 2026-11-16｜Preferred Networks｜PFNとSEMIFIVE、AI推論向け次世代半導体 MN-Core L2000シリーズ の開発で協業｜https://www.preferred.jp/ja/news/pr20261116
- 2026-11-16｜NVIDIA｜NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing｜https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing
- 2026-11-16｜AMD｜AMD-Powered Lux Supercomputer Opens to Scientific Users at Oak Ridge, Becoming First AI Factory for DOE’s Genesis Mission｜https://newsroom.amd.com/news/amd-powered-lux-supercomputer-opens-scientific-users/
- 2026-11-12｜imec｜ASRA and imec release joint architectural requirements｜https://www.imec-int.com/en/press/asra-and-imec-release-joint-architectural-requirements-interoperable-automotive-chiplets
- 2026-11-12｜AMD｜AMD Advances the Instinct MI400 Series for AI and Scientific Computing｜https://newsroom.amd.com/news/amd-advances-instinct-mi400-series-ai-scientific-computing/

### T08 先端パッケージ・チップレット（8件、前の期間 1件）
- 2026-12-08｜Rapidus｜最先端半導体の開発・量産を支えるグローバルエコシステム「Rapidus CORE」を拡充 ～Design Solution、IP、EDA、Cloud、Chiplet Solutionの5カテゴリー、参画企業は計37社に～｜https://www.rapidus.inc/news_topics/news-info/20261208-1/
- 2026-12-08｜DNP｜半導体関連事業の生産基盤強化に向けて埼玉県・上福岡工場に新棟を建設｜https://www.dnp.co.jp/news/detail/20178857_1587.html
- 2026-12-07｜レゾナック｜高密度化・大型化に対応する先端半導体パッケージの一体開発・評価を実現しました －高まるニーズに対応できる国内企業の競争力強化に貢献－｜https://www.resonac.com/jp/news/2026/12/07/4133.html
- 2026-12-03｜富士フイルム｜フィルム型ポリイミドのサンプル試作を開始 製造・品質保証体制の構築を加速｜https://www.fujifilm.com/jp/ja/news/list/14262
- 2026-12-03｜DNP｜TGVガラスコア基板の量産に向けて生産ラインを新設｜https://www.dnp.co.jp/news/detail/20178844_1587.html
- 2026-11-27｜レーザーテック｜新製品 Die to Wafer積層プロセス向けD2Wオーバーレイ測定装置OLICシリーズを発表｜https://www.lasertec.co.jp/news/2026/20261127_3942.html
- 2026-11-25｜レゾナック｜レゾナック、パネルレベルパッケージ向け感光性絶縁フィルム「RR-X」を開発 ～ アルカリ水溶液現像に対応し、次世代の高密度半導体パッケージを支える絶縁材料 ～｜https://www.resonac.com/jp/news/2026/11/25/4122.html
- 2026-11-12｜imec｜ASRA and imec release joint architectural requirements｜https://www.imec-int.com/en/press/asra-and-imec-release-joint-architectural-requirements-interoperable-automotive-chiplets

### T24 ロボティクス・フィジカルAI（7件、前の期間 8件）
- 2026-12-09｜富士通｜人とマルチロボットによる高精度かつ安全な協働を支援するフィジカルAIプラットフォーム「Fujitsu Kozuchi Physical OS」のV1.0を開発｜https://global.fujitsu/ja-jp/pr/news/2026/12/09-01
- 2026-12-07｜AMD｜AMD Acquires Robotec.ai to Advance Physical AI and Robotics Simulation｜https://newsroom.amd.com/news/amd-deal-advances-physical-ai-robotics-simulation/
- 2026-12-03｜富士通｜富士通、ガートナー社の2026年11月の「Gartner® Emerging Market Quadrant for Physical AI Services - Established Vendors」レポートでMarket Shapersの１社として評価｜https://global.fujitsu/ja-jp/pr/news/2026/12/03-01
- 2026-12-01｜三菱電機｜三菱電機の「パズルキューブを最速で解くロボット」ギネス世界記録™を更新｜https://www.mitsubishielectric.co.jp/ja/pr/2026/1201_fa/
- 2026-12-01｜NVIDIA｜NVIDIA Accelerates US Leadership With Infrastructure Across Energy, Robotics, Healthcare and Quantum Research｜https://nvidianews.nvidia.com/news/nvidia-accelerates-us-leadership-with-infrastructure-across-energy-robotics-healthcare-and-quantum-research
- 2026-11-30｜住友電気工業｜ロボットの小型・軽量化、高機能化を支える技術を「RoboNext 2026」に出展 ～高耐久な配線材、高速光伝送、圧電センサワイヤなど多彩な技術を提案～｜https://sumitomoelectric.com/jp/press/2026/11/prs140
- 2026-11-25｜住友電気工業｜生成AI対話型ロボットで高齢者の暮らしを支援～長門市・ながとてれびと地域見守りサービスの実証を開始～｜https://sumitomoelectric.com/jp/press/2026/11/prs138

### T29 セキュリティ・経済安保（7件、前の期間 9件）
- 2026-12-01｜東京応化｜「2026 TSMC Supply Chain Management Forum」にて 「2026 TSMC Excellent Performance Award」を受賞｜https://www.tok.co.jp/news/2026/261201
- 2026-11-30｜NVIDIA｜NVIDIA Announces Expanded National Security and Export Controls Compliance Programs｜https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs
- 2026-11-26｜ソフトバンク｜会話の内容をリアルタイムでレンズに表示するスマートグラスを従業員の情報保障として導入 〜外部のサーバーにデータを送らず端末内で音声の文字起こしが可能なアプリを約2カ月で独自開発して、セキュリティーを確保～｜https://www.softbank.jp/corp/news/press/sbkk/2026/20261126_02/
- 2026-11-26｜NTTドコモビジネス｜YCC情報システム、AIを駆使してサイバー攻撃の脅威を分析・自動対処する「AI SOC」を導入｜https://www.ntt.com/about-us/press-releases/news/article/2026/1126.html
- 2026-11-25｜富士通｜OpenAIとの連携を拡大し、攻撃者視点で実際に悪用できる脆弱性を特定するサービスを提供開始｜https://global.fujitsu/ja-jp/pr/news/2026/11/25-01
- 2026-11-17｜NVIDIA｜NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout｜https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout
- 2026-11-12｜AMD｜AMD Provides Built-in Protection from Physical Attacks for Security-Critical Systems｜https://newsroom.amd.com/news/amd-advances-built-in-protection-physical-attacks-security-critical-systems/

### T21 量子技術（6件、前の期間 6件）
- 2026-12-08｜富士通｜富士通、ガートナー社の2026年11月の「Gartner® Emerging Market Quadrant for Quantum Computing- Established Vendors」レポートでPace Settersの1社として評価｜https://global.fujitsu/ja-jp/pr/news/2026/12/08-01
- 2026-12-01｜NVIDIA｜NVIDIA Accelerates US Leadership With Infrastructure Across Energy, Robotics, Healthcare and Quantum Research｜https://nvidianews.nvidia.com/news/nvidia-accelerates-us-leadership-with-infrastructure-across-energy-robotics-healthcare-and-quantum-research
- 2026-11-30｜三菱電機｜中性原子型量子コンピューター向けに低遅延な量子測定制御システムを開発｜https://www.mitsubishielectric.co.jp/ja/pr/2026/1130_rd/
- 2026-11-16｜NVIDIA｜NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing｜https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing
- 2026-11-14｜理研｜少ない量子ビットで多くの量子情報を守る｜https://www.riken.jp/press/2026/20261114_2/index.html
- 2026-11-12｜理研｜量子もつれの「隠れた構造」に普遍的な速度限界｜https://www.riken.jp/press/2026/20261112_1/index.html

### T10 プロセッサ・ISA・SoC（5件、前の期間 14件）
- 2026-12-10｜STMicro｜STM32 pioneering the convergence era｜https://newsroom.st.com/media-center/press-item.html/stm32-pioneering-the-convergence-era-2026.html
- 2026-11-30｜AMD｜6th Gen AMD EPYC CPUs Power New Amazon EC2 C9a Instance Preview｜https://newsroom.amd.com/news/6th-gen-epyc-power-amazon-ec2-c9a-instance-preview/
- 2026-11-16｜Preferred Networks｜PFNとSEMIFIVE、AI推論向け次世代半導体 MN-Core L2000シリーズ の開発で協業｜https://www.preferred.jp/ja/news/pr20261116
- 2026-11-16｜NVIDIA｜NVIDIA Expands Vera CPU Platform to Accelerate Scientific Discovery｜https://nvidianews.nvidia.com/news/nvidia-expands-vera-cpu-platform-to-accelerate-scientific-discovery
- 2026-11-12｜imec｜ASRA and imec release joint architectural requirements｜https://www.imec-int.com/en/press/asra-and-imec-release-joint-architectural-requirements-interoperable-automotive-chiplets

### T27 医療・バイオ計測（5件、前の期間 2件）
- 2026-12-08｜産総研｜スマートELISA、企業向け供給を開始へ｜https://www.aist.go.jp/aist_j/press_release/pr2026/pr20261208/pr20261208.html
- 2026-12-01｜テルモ｜テルモ、1本のカテーテルで超音波と近赤外光の2種類の画像を取得できる日本初の血管内画像診断用システムを発売 Dual Sensor System™により、カテーテル治療の意思決定をサポート｜https://www.terumo.co.jp/newsrelease/detail/20261201/11711
- 2026-12-01｜NVIDIA｜NVIDIA Accelerates US Leadership With Infrastructure Across Energy, Robotics, Healthcare and Quantum Research｜https://nvidianews.nvidia.com/news/nvidia-accelerates-us-leadership-with-infrastructure-across-energy-robotics-healthcare-and-quantum-research
- 2026-11-30｜テルモ｜テルモ、呼吸数も測定できるパルスオキシメータ「ファインパルス RR」を発売 血中酸素飽和度・脈拍数・呼吸数の測定から電子カルテへの記録までをサポート｜https://www.terumo.co.jp/newsrelease/detail/20261130/11706
- 2026-11-24｜Infineon｜EU research project “Listen2Future” makes acoustic sensors for healthcare, energy and industry smaller and smarter｜https://www.infineon.com/press-release/2026/infpr202611-032

### T15 アナログ・ミックスドシグナル（5件、前の期間 0件）
- 2026-12-08｜ローム｜AIサーバー光通信向け超小型Si-Capを開発｜https://www.rohm.co.jp/news-detail?news-title=2026-12-08_news_silicon-capacitor&defaultGroupId=false
- 2026-12-03｜ローム｜二輪車の燃料噴射装置ECUの小型化に貢献する制御用ドライバIC｜https://www.rohm.co.jp/news-detail?news-title=2026-12-03_news_engine-control-driver&defaultGroupId=false
- 2026-12-01｜アドバンテスト｜T2000のアナログICテスト対応領域を拡大する新モジュール「MPVI128」を発表｜https://www.advantest.com/ja/news/2026/20261201.html
- 2026-11-30｜富士フイルム｜抗体薬物複合体（ADC）の安定性向上に貢献する新コンジュゲーション技術を開発｜https://www.fujifilm.com/jp/ja/news/list/14247
- 2026-11-26｜ローム｜最大12Aの大電流に対応する降圧DC-DCコンバータICを開発｜https://www.rohm.co.jp/news-detail?news-title=2026-11-26_news_dcdc&defaultGroupId=false

### T05 検査・計測・品質（5件、前の期間 0件）
- 2026-12-08｜アドバンテスト｜量産向けダイレベル・プローバ「HA1210」を発表｜https://www.advantest.com/ja/news/2026/20261208_02.html
- 2026-12-07｜アドバンテスト｜AI駆動型テストセルを実現する「ACS Edge 4.0」を発表｜https://www.advantest.com/ja/news/2026/20261207_02.html
- 2026-12-07｜アドバンテスト｜次世代高電力デバイス向けの高度な温度制御を実現するバーンイン・テストシステム「6037」を発表｜https://www.advantest.com/ja/news/2026/20261207.html
- 2026-11-27｜レーザーテック｜新製品 Die to Wafer積層プロセス向けD2Wオーバーレイ測定装置OLICシリーズを発表｜https://www.lasertec.co.jp/news/2026/20261127_3942.html
- 2026-11-17｜アドバンテスト｜次世代AI/HPCデバイス向けにV93000 EXA Scale用の新テストヘッド「EXA Scale QX」を発表｜https://www.advantest.com/ja/news/2026/20261117.html

### T25 エッジAI・認識（5件、前の期間 4件）
- 2026-12-04｜キオクシア｜高精度な視覚認識と高い説明可能性を両立する「視野特化型視覚AIモデル技術」を開発｜https://www.kioxia.com/ja-jp/about/news/2026/20261204-1.html
- 2026-12-01｜産総研｜3D認識AIの識別能力と弱点を見極める検証方法を開発｜https://www.aist.go.jp/aist_j/press_release/pr2026/pr20261201_2/pr20261201_2.html
- 2026-11-26｜ソフトバンク｜会話の内容をリアルタイムでレンズに表示するスマートグラスを従業員の情報保障として導入 〜外部のサーバーにデータを送らず端末内で音声の文字起こしが可能なアプリを約2カ月で独自開発して、セキュリティーを確保～｜https://www.softbank.jp/corp/news/press/sbkk/2026/20261126_02/
- 2026-11-24｜パナソニック コネクト｜ローカル環境で利用可能な議事録作成AIアプリケーション 「Panasonic PC Edge AI Note Taker」を提供開始｜https://news.panasonic.com/jp/press/jn261124-2
- 2026-11-18｜富士通｜日本スポーツ振興センターと富士通、体操選手の国際競技力向上に向けて、骨格認識AIを活用した先進的な共同研究を開始｜https://global.fujitsu/ja-jp/pr/news/2026/11/18-02

### T26 エネルギー変換・蓄電・水素（5件、前の期間 1件）
- 2026-11-30｜Preferred Networks｜PFNとStarlight Engine、トカマク型統合実証プラント「FAST」によるフュージョン（核融合）エネルギーの発電実証に向け、 物理シミュレーションとAIを融合し、発電プラント設計AI技術の構築で協業｜https://www.preferred.jp/ja/news/pr20261130
- 2026-11-27｜産総研｜冬までに水素を貯めるビル運用の仕組みを確立｜https://www.aist.go.jp/aist_j/press_release/pr2026/pr20261127/pr20261127.html
- 2026-11-26｜産総研｜高性能な熱電変換材料を安定して製造する鍵の一つはプロセス中の酸化制御｜https://www.aist.go.jp/aist_j/press_release/pr2026/pr20261126/pr20261126.html
- 2026-11-16｜産総研｜ミドリムシ由来材料で作るフッ素フリーのリチウムイオン電池正極用バインダー｜https://www.aist.go.jp/aist_j/press_release/pr2026/pr20261116/pr20261116.html
- 2026-11-16｜NIMS｜熱電材料「ZnSb」、低コストと発電性能の両立をデバイスで実証 — 最高性能だけでなく「性能対コスト」で熱電材料を再評価 —｜https://www.nims.go.jp/press/2026/11/202611160.html

### T17 パワー半導体（4件、前の期間 6件）
- 2026-12-11｜ルネサス｜ルネサス、GaNおよび先進的なパワーモジュール技術の基盤となるイノベーションを保護するため、Navitasに対して反訴を提起｜https://www.renesas.com/ja/about/newsroom/renesas-files-counterclaims-against-navitas-protect-foundational-innovations-gan-and-advanced-power
- 2026-12-10｜住友電気工業｜新規結晶の窒素極性GaNを用いた次世代基地局向けGaN HEMTの実用化技術を開発 ―信頼性・量産性を向上し、通信の高速化・大容量化に貢献―｜https://sumitomoelectric.com/jp/press/2026/12/prs146
- 2026-12-04｜三菱電機｜「S帯200W GaN増幅器」「L／S帯20W GaN増幅器」サンプル提供開始｜https://www.mitsubishielectric.co.jp/ja/pr/2026/1204_sd/
- 2026-11-24｜STMicro｜STMicroelectronics introduces VL53LB, its smallest Time-of-Flight ranging sensor that completes the FlightSense™ portfolio, bringing longer-range depth sensing to slimmer, lower-power devices｜https://newsroom.st.com/media-center/press-item.html/stmicroelectronics-introduces-vl53lb-its-smallest-time-of-flight-ranging-sensor-p4806.html

### T12 DRAM・HBM（4件、前の期間 0件）
- 2026-12-12｜IEDM｜Driving AI Memory Innovation: From Device Technology to AI Memory Platform｜https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf#4e2d8de8c5
- 2026-12-12｜IEDM｜Addressing the AI Memory Bottleneck with PIM/PNM-Based Attention Disaggregation｜https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf#121f07dc91
- 2026-12-10｜マイクロン｜Micron First to Ship Automotive-Grade LPDDR6, Accelerating AI at the Intelligent Edge｜https://investors.micron.com/news/press-release/2026/Micron-First-to-Ship-Automotive-Grade-LPDDR6-Accelerating-AI-at-the-Intelligent-Edge/default.aspx
- 2026-11-26｜キオクシア｜キオクシアとNVIDIAのコラボレーションで、SSDを活用したHBMの実効容量拡張に向けたAI向け実証を開始｜https://www.kioxia.com/ja-jp/business/news/2026/20261126-1.html

### T19 MEMS・センサ（4件、前の期間 1件）
- 2026-12-01｜テルモ｜テルモ、1本のカテーテルで超音波と近赤外光の2種類の画像を取得できる日本初の血管内画像診断用システムを発売 Dual Sensor System™により、カテーテル治療の意思決定をサポート｜https://www.terumo.co.jp/newsrelease/detail/20261201/11711
- 2026-11-30｜テルモ｜テルモ、呼吸数も測定できるパルスオキシメータ「ファインパルス RR」を発売 血中酸素飽和度・脈拍数・呼吸数の測定から電子カルテへの記録までをサポート｜https://www.terumo.co.jp/newsrelease/detail/20261130/11706
- 2026-11-24｜STMicro｜STMicroelectronics introduces VL53LB, its smallest Time-of-Flight ranging sensor that completes the FlightSense™ portfolio, bringing longer-range depth sensing to slimmer, lower-power devices｜https://newsroom.st.com/media-center/press-item.html/stmicroelectronics-introduces-vl53lb-its-smallest-time-of-flight-ranging-sensor-p4806.html
- 2026-11-24｜Infineon｜EU research project “Listen2Future” makes acoustic sensors for healthcare, energy and industry smaller and smarter｜https://www.infineon.com/press-release/2026/infpr202611-032

### T13 不揮発メモリ・記憶媒体（4件、前の期間 3件）
- 2026-11-28｜NIMS｜物質中の「波の揺らぎ」を読む単純な回路で、物理AI計算を高性能に — 磁性体で実証、少ない読み出し信号で従来を上回る計算性能を達成 —｜https://www.nims.go.jp/press/2026/11/202611280.html
- 2026-11-26｜キオクシア｜GPUとのダイレクトアクセスによってAIシステムの実効メモリ容量を拡張可能なSuper High IOPS SSD「KIOXIA GP2シリーズ」の開発について｜https://www.kioxia.com/ja-jp/business/news/2026/20261126-2.html
- 2026-11-26｜キオクシア｜キオクシアとNVIDIAのコラボレーションで、SSDを活用したHBMの実効容量拡張に向けたAI向け実証を開始｜https://www.kioxia.com/ja-jp/business/news/2026/20261126-1.html
- 2026-11-25｜キオクシア｜AI向け次世代低遅延・高性能フラッシュメモリ「XL-FLASH™第3世代」の参考展示について｜https://www.kioxia.com/ja-jp/business/news/2026/20261125-1.html

### T04 成膜・エッチング・プロセス装置（3件、前の期間 2件）
- 2026-12-08｜三菱電機｜半導体製造装置でナノメートル級の位置決めを実現するアクチュエーターを開発｜https://www.mitsubishielectric.co.jp/ja/pr/2026/1208_rd/
- 2026-12-07｜産総研｜半導体製造で使用されるガス・薬液のCO 2 排出原単位データセットを構築｜https://www.aist.go.jp/aist_j/press_release/pr2026/pr20261207/pr20261207.html
- 2026-11-27｜住友電気工業｜半導体製造を支える独自の高機能材料 架橋フッ素樹脂FEX®、ポアフロン®、Slidea®を 「SEMICON Japan 2026」に出展｜https://sumitomoelectric.com/jp/press/2026/11/prs139

### T06 先端ロジック・微細化（3件、前の期間 4件）
- 2026-12-08｜Rapidus｜最先端半導体の開発・量産を支えるグローバルエコシステム「Rapidus CORE」を拡充 ～Design Solution、IP、EDA、Cloud、Chiplet Solutionの5カテゴリー、参画企業は計37社に～｜https://www.rapidus.inc/news_topics/news-info/20261208-1/
- 2026-12-07｜レゾナック｜高密度化・大型化に対応する先端半導体パッケージの一体開発・評価を実現しました －高まるニーズに対応できる国内企業の競争力強化に貢献－｜https://www.resonac.com/jp/news/2026/12/07/4133.html
- 2026-12-01｜富士フイルム｜台湾・新竹の先端半導体材料の新工場が竣工｜https://www.fujifilm.com/jp/ja/news/list/14244

### T28 製造DX・デジタルツイン・材料探索（3件、前の期間 3件）
- 2026-12-07｜AMD｜AMD Acquires Robotec.ai to Advance Physical AI and Robotics Simulation｜https://newsroom.amd.com/news/amd-deal-advances-physical-ai-robotics-simulation/
- 2026-12-03｜NIMS｜データ駆動型材料研究で次世代HDD材料を効率探索 — 研究データ基盤「RDE」と材料探索ソフトウェア「NIMO」の連携 —｜https://www.nims.go.jp/press/2026/12/202612030.html
- 2026-12-02｜富士通｜社会運営を最適化する「Intelligent Society」の実現に向けて、デジタルツインの自動組立を可能にするDigital Twin Intelligenceフレームワークを開発｜https://global.fujitsu/ja-jp/pr/news/2026/12/02-01

### T02 プロセス材料（レジスト・ガス・薬液・実装材料）（3件、前の期間 1件）
- 2026-12-03｜富士フイルム｜フィルム型ポリイミドのサンプル試作を開始 製造・品質保証体制の構築を加速｜https://www.fujifilm.com/jp/ja/news/list/14262
- 2026-12-03｜富士フイルム｜先端レジストへの投資を拡大、開発・品質保証設備を増強｜https://www.fujifilm.com/jp/ja/news/list/14260
- 2026-12-01｜富士フイルム｜台湾・新竹の先端半導体材料の新工場が竣工｜https://www.fujifilm.com/jp/ja/news/list/14244

### T16 高周波・無線デバイス（2件、前の期間 2件）
- 2026-12-09｜産総研｜次世代高周波デバイス材料ScAlNの結晶成長過程を可視化｜https://www.aist.go.jp/aist_j/press_release/pr2026/pr20261209/pr20261209.html
- 2026-12-09｜NIMS｜次世代高周波デバイス材料ScAlNの結晶成長過程を可視化 — ナノスケールの結晶構造と方位を4D-STEM像から自動解析する新手法 —｜https://www.nims.go.jp/press/2026/12/202612090.html

### T20 光電融合・シリコンフォトニクス（2件、前の期間 2件）
- 2026-12-08｜ローム｜AIサーバー光通信向け超小型Si-Capを開発｜https://www.rohm.co.jp/news-detail?news-title=2026-12-08_news_silicon-capacitor&defaultGroupId=false
- 2026-12-03｜STMicro｜STMicroelectronics to expand silicon-photonics design and development capabilities with the acquisition of PICadvanced｜https://newsroom.st.com/media-center/press-item.html/stmicroelectronics-to-expand-silicon-photonics-design-and-development-capabilities-with-the-acquisition-of-picadvanced-2026-c3429.html

### T03 リソグラフィ・EUV（2件、前の期間 0件）
- 2026-12-08｜DNP｜半導体関連事業の生産基盤強化に向けて埼玉県・上福岡工場に新棟を建設｜https://www.dnp.co.jp/news/detail/20178857_1587.html
- 2026-11-27｜レーザーテック｜新製品 EUV露光プロセス向けウェハ裏⾯異物検査装置DHIOSシリーズ「BS300」を発表｜https://www.lasertec.co.jp/news/2026/20261127_3941.html

### T09 EDA・設計手法（1件、前の期間 0件）
- 2026-12-08｜Rapidus｜最先端半導体の開発・量産を支えるグローバルエコシステム「Rapidus CORE」を拡充 ～Design Solution、IP、EDA、Cloud、Chiplet Solutionの5カテゴリー、参画企業は計37社に～｜https://www.rapidus.inc/news_topics/news-info/20261208-1/

### T22 通信・ネットワーク機器（1件、前の期間 3件）
- 2026-12-01｜NTTドコモビジネス｜NTTドコモビジネス、米IDC社の「IDC MarketScape：Japan Enterprise Private 5G Solutions 2026 Vendor Assessment」でリーダーに選出｜https://www.ntt.com/about-us/press-releases/news/article/2026/1201.html

### T18 イメージセンサ・光検出（1件、前の期間 4件）
- 2026-11-24｜STMicro｜STMicroelectronics introduces VL53LB, its smallest Time-of-Flight ranging sensor that completes the FlightSense™ portfolio, bringing longer-range depth sensing to slimmer, lower-power devices｜https://newsroom.st.com/media-center/press-item.html/stmicroelectronics-introduces-vl53lb-its-smallest-time-of-flight-ranging-sensor-p4806.html

### 期間内の記事が無い大テーマ：T01・T07・T14・T23

## 大テーマ別の件数（収集した全期間 2020-08-17〜）と主な機関
全期間で0件のテーマは、見落としているプレイヤーがいる（または辞書の不足）可能性が高い。summaries.json の quiet に、0件の理由の見立てと、収集先に足す候補の機関を書く。

- T01 結晶・ウェハ・基板材料：期間 0件／全期間 0件
- T02 プロセス材料（レジスト・ガス・薬液・実装材料）：期間 3件／全期間 32件（富士フイルム19、レゾナック8、JSR3）
- T03 リソグラフィ・EUV：期間 2件／全期間 39件（imec11、レーザーテック6、東京エレクトロン6）
- T04 成膜・エッチング・プロセス装置：期間 3件／全期間 35件（LSTC4、キオクシア4、東京エレクトロン3）
- T05 検査・計測・品質：期間 5件／全期間 8件（アドバンテスト6、レーザーテック1、東京エレクトロン1）
- T06 先端ロジック・微細化：期間 3件／全期間 107件（Rapidus20、SSDM19、富士フイルム11）
- T07 ファウンドリ・受託生産：期間 0件／全期間 20件（Rapidus6、Infineon5、NVIDIA3）
- T08 先端パッケージ・チップレット：期間 8件／全期間 65件（レゾナック16、imec11、Rapidus7）
- T09 EDA・設計手法：期間 1件／全期間 6件（Rapidus2、ミライズ2、LSTC1）
- T10 プロセッサ・ISA・SoC：期間 5件／全期間 129件（ルネサス39、STMicro28、AMD21）
- T11 AI演算・アクセラレータ：期間 17件／全期間 234件（NVIDIA86、AMD40、Infineon16）
- T12 DRAM・HBM：期間 4件／全期間 26件（IEDM5、SSDM5、マイクロン3）
- T13 不揮発メモリ・記憶媒体：期間 4件／全期間 100件（キオクシア56、SSDM21、NIMS7）
- T14 IP・FPGA（設計資産・再構成可能論理）：期間 0件／全期間 6件（Rapidus2、STMicro1、NTTドコモビジネス1）
- T15 アナログ・ミックスドシグナル：期間 5件／全期間 44件（SSDM7、ローム6、Infineon5）
- T16 高周波・無線デバイス：期間 2件／全期間 64件（JAXA13、STMicro9、ソフトバンク6）
- T17 パワー半導体：期間 4件／全期間 135件（Infineon24、SSDM22、ミライズ18）
- T18 イメージセンサ・光検出：期間 1件／全期間 85件（理研30、ソニーセミコン12、STMicro9）
- T19 MEMS・センサ：期間 4件／全期間 41件（STMicro16、ミライズ6、Infineon4）
- T20 光電融合・シリコンフォトニクス：期間 2件／全期間 47件（IEDM10、STMicro7、SSDM6）
- T21 量子技術：期間 6件／全期間 132件（理研42、富士通15、NVIDIA15）
- T22 通信・ネットワーク機器：期間 1件／全期間 83件（ソフトバンク41、NVIDIA14、NTTドコモビジネス13）
- T23 システムソフト・組込み：期間 0件／全期間 6件（Infineon3、ルネサス1、STMicro1）
- T24 ロボティクス・フィジカルAI：期間 7件／全期間 133件（NVIDIA30、ファナック12、パナソニック コネクト12）
- T25 エッジAI・認識：期間 5件／全期間 80件（NTTドコモビジネス14、ソフトバンク13、NVIDIA10）
- T26 エネルギー変換・蓄電・水素：期間 5件／全期間 92件（住友電気工業22、理研20、NIMS14）
- T27 医療・バイオ計測：期間 5件／全期間 55件（オリンパス12、テルモ11、NVIDIA11）
- T28 製造DX・デジタルツイン・材料探索：期間 3件／全期間 33件（NVIDIA17、ソフトバンク4、NIMS3）
- T29 セキュリティ・経済安保：期間 7件／全期間 99件（NTTドコモビジネス28、ソフトバンク11、富士通9）

## 未分類の見出し（94件。新しいタグ候補を探す）
- 2026-12-12｜IEDM｜Technology Trends in the IDM Semiconductor Business
- 2026-12-12｜IEDM｜AI Driven Semiconductor Paradigm Shift: Optimizing the Semiconductor Industry from Device Scaling to System Integration
- 2026-12-11｜理研｜植物独自の二酸化炭素感知の分子機構を解明
- 2026-12-11｜富士フイルム｜新興国を中心に展開する健診センター「NURA」「グシ平和賞」を受賞
- 2026-12-11｜富士フイルム｜ヒトiPS細胞由来神経細胞を用いた薬効評価モデルでALS研究に貢献
- 2026-12-11｜DNP｜EUのデジタルプロダクトパスポート対応を支援するサービスを開始
- 2026-12-10｜産総研｜海水中でのプラスチックの生分解性を実験室で加速評価
- 2026-12-10｜理研｜不妊治療における卵子の発生能予測に新たな手がかり
- 2026-12-10｜ローム｜Solist-AI™スタータキットを発売
- 2026-12-10｜JSR｜KBI Biopharma、米国商用製造施設が医薬品外国製造業者認定を取得
- 2026-12-08｜富士フイルム｜ペニシリン系抗菌薬の原薬工場が富山県で竣工
- 2026-12-08｜三菱電機｜三菱電機と神鋼環境ソリューションが汚泥脱水設備の高度自律運転技術に関する共同開発契約を締結
- 2026-12-08｜Preferred Networks｜PFN、翻訳特化型大規模言語モデル PLaMo 3 Translateを 低価格・高品質なAI翻訳APIとして提供開始
- 2026-12-08｜NTTドコモビジネス｜Emerald AIとNTTドコモビジネス、AI時代のデータセンターにおける電力利用の最適化に向けた検討に関する覚書を締結
- 2026-12-08｜AMD｜Creative Strategies’ Research Supports AMD Full-Stack Strategy for Agentic AI
- 2026-12-07｜理研｜タンパク質合成を担うリボソームに多数の脂質修飾を発見
- 2026-12-07｜理研｜網膜に眠る再生能力を呼び覚ます
- 2026-12-07｜安川電機｜当社取締役 久保田由美恵が日経ウーマン「ウーマン・オブ・ザ・イヤー2027」大賞を受賞
- 2026-12-04｜産総研｜サンゴ礁を守る物差しは、海底の砂にあった
- 2026-12-04｜理研｜遺伝子情報から細胞の特徴を予測
- 2026-12-04｜富士通｜EUの炭素国境調整メカニズム（CBAM）対応に向け、国や地域、企業をまたぐCO2排出量データ連携の実証実験を実施
- 2026-12-04｜レーザーテック｜TSMC社より2026 TSMC Excellent Performance Awardを受賞
- 2026-12-04｜TSMC｜TSMC Celebrates Continued U.S. Expansion
- 2026-12-04｜AMD｜AMD and TSMC: Building the Future of Advanced Computing in America
- 2026-12-03｜NTTドコモビジネス｜NTTドコモビジネス、タニウム社の2026年「Global Partner Award」で日本市場の成長への貢献が評価され「Japan Growth Partner of the Year」を受賞
- 2026-12-03｜JAXA｜JAXAと株式会社デジオン、「SAR衛星データ×生成AIによる認知支援サービス事業」に関する共創活動を開始
- 2026-12-02｜理研｜泳ぐは粒子、導くは渦
- 2026-12-02｜理研｜人工冬眠で変わる腸内細菌のバランス
- 2026-12-02｜理研｜放射光を用いた単繊維の新たな鑑定法開発に成功
- 2026-12-02｜ミライズ｜ミライズテクノロジーズ、第40回中日産業技術賞において経済産業大臣賞を受賞
- 2026-12-02｜パナソニック コネクト｜AIを活用して広告審査業務を支援 「AI広告審査サポートサービス」を提供開始
- 2026-12-02｜AMD｜AMD and HPE Accelerate AI Deployment and Enterprise Modernization for Customers
- 2026-12-01｜産総研｜AIでセラミックスの微細組織画像から強度を予測する新技術を開発しました
- 2026-12-01｜理研｜電子のスピンはどう並ぶ？
- 2026-12-01｜NVIDIA｜NVIDIA and US Technology Leaders Make Agents Faster and Safer
- 2026-12-01｜NVIDIA｜Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference
- 2026-12-01｜NVIDIA｜NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers
- 2026-12-01｜NVIDIA｜NVIDIA Open Models Advance Frontier for Enterprises and Industries
- 2026-12-01｜NTTドコモビジネス｜NTTワールドエンジニアリングマリン株式会社の帰属先変更について
- 2026-12-01｜JAXA｜航空機用複合材料の認証プロセスを日本国内で実施可能とする「NCAMP日本支部」を設立
- 2026-12-01｜JAXA｜イプシロンロケット7号機（イプシロンSロケット実証機）の打上げ
- 2026-12-01｜DNP｜（開示事項の経過）オーストリア上場企業「AUSTRIACARD HOLDINGS AG」株式の公開買付けの決済完了に伴う子会社の異動及び追加の公開買付期間の結果に関するお知らせ
- 2026-12-01｜DNP｜多様な人材の力を活かす組織づくりに向けて経営層向け講演・座談会を開催
- 2026-11-30｜産総研｜小笠原諸島下のマグマ発生メカニズムに新たな知見
- 2026-11-30｜理研｜深海鉱物がアミノ酸からHCNを生成
- 2026-11-30｜パナソニック コネクト｜公的モバイルID認証サービス「VeriMe」、iPhoneのマイナンバーカードを利用したブラウザでの本人確認に対応
- 2026-11-30｜NIMS｜高温で磁化の動きを捉え、次世代HDD材料設計に新指針 — ネオジム添加で磁化の動き方を制御、書き込み信頼性の向上に期待 —
- 2026-11-30｜DNP｜店舗・イベント会場でオリジナルグッズを製作できるテキスタイルプリンターを発売
- 2026-11-27｜産総研｜ヒト神経幹細胞の代謝と運命をつなぐ仕組みを解明
- 2026-11-27｜理研｜エタノール処理で植物が塩害に強くなる仕組みを解明
- 2026-11-27｜富士通｜富士通、TOTO様と横浜市立盲特別支援学校様との共創を通じて、触覚と視覚で空間を把握できる「未来のトイレ」体験のプロトタイプを開発
- 2026-11-27｜三菱電機｜大気社とAIデータセンター向け冷却ソリューション分野における協業の覚書を締結
- 2026-11-27｜ソフトバンク｜日本初、「Infrinia AI Cloud OS」が「Kubernetes Conformance」と「Kubernetes AI Conformance」の二つの認証を取得～国際的な標準仕様への準拠により、AIワークロードの相互運用性の向上とグローバル展開を推進～
- 2026-11-27｜NTTドコモビジネス｜NTTドコモビジネス、「第19回ASPIC AI・クラウドアワード2026」で「AIデータセンター部門 総合グランプリ」を受賞
- 2026-11-27｜JAXA｜日本人宇宙飛行士候補者の新規募集に関する発表
- 2026-11-26｜理研｜生きた細胞内でタンパク質の液滴形成から成熟までを捉える
- 2026-11-26｜理研｜マウスの体作りにおいて頭部-尾部の方向を決める「最初のきっかけ」を解明
- 2026-11-26｜東京エレクトロン｜「PRIDE指標2026」ゴールド認定を取得
- 2026-11-26｜テルモ｜テルモ、ナイジェリア連邦共和国／鎌状赤血球症における血液交換療法の医療体制構築に向けた、自動血液処理（WBA）による血液製剤供給インフラのDX化実証事業が、経済産業省の令和7年度補正グローバルサウス未来志向型共創等事業費補助金（小規模実証・ＦＳ事業）に採択
- 2026-11-26｜アドバンテスト｜トピックス TSMC社から「Excellent Performance Award」を2年連続で受賞
- 2026-11-25｜三菱電機｜「第74回電気科学技術奨励賞」を受賞
- 2026-11-25｜パナソニック コネクト｜パナソニック コネクトの本人確認ソリューションが、足利銀行の全134店舗の窓口に本格導入
- 2026-11-25｜NTTドコモビジネス｜NTTドコモビジネス、Microsoft Japan Partner of the Year 2026で「Sustainability Changemaker Award」を受賞
- 2026-11-25｜DNP｜DNPグループ31社が「PRIDE指標2026」で最高位「ゴールド」に認定
- 2026-11-24｜東京エレクトロン｜TSMC社から 2026 TSMC Excellent Performance Awardを受賞
- 2026-11-24｜富士通｜AIで離院時刻を予測し、通院時の交通予約を自動化する実証実験を川崎市で開始
- 2026-11-24｜アドバンテスト｜トピックス PGL Major Singapore 2026のスポンサーシップを発表
- 2026-11-24｜JAXA｜地球観測データ公開系情報システムへの不正アクセスによる情報漏洩
- 2026-11-20｜産総研｜結晶の中にある小さな孔の正体は「分子の抜け跡」だった！
- 2026-11-20｜富士通｜富士通、ファミリーマート様と因果AIを活用した脱炭素製品の購買行動分析と需要創出を目指した実証実験を開始
- 2026-11-20｜STMicro｜STMicroelectronics invests more than 100 million euros to strengthen the production capacities of its Rousset site
- 2026-11-20｜JAXA｜H3ロケットの民間による打上げへの段階的移行
- 2026-11-19｜理研｜狙ったタンパク質の上でだけスイッチオンする光触媒
- 2026-11-19｜富士通｜富士通、Google Cloudと戦略的パートナーシップを拡大し、お客様のAIトランスフォーメーションを幅広く支援
- 2026-11-19｜信越化学｜信越化学、出光興産株式会社とカーボンニュートラルに向けて、 CO₂固定化材料「カルカーボ®」を配合したPVC材料を共同開発
- 2026-11-18｜産総研｜高速金属膜コーティングで粉体に新たな機能を
- 2026-11-18｜理研｜エクサスケールスパコンを用いた世界最高分解能の天の川銀河のシミュレーション
- 2026-11-18｜ソフトバンク｜スマホで撮影したバスケの試合映像をAIで解析する技術を実証～ハイライト動画やスタッツの自動生成を通して、競技環境の向上と次世代育成を推進～
- 2026-11-18｜imec｜Opening of imec Finland, Espoo R&D center
- 2026-11-18｜NTTドコモビジネス｜令和8年熊本地震の復旧・復興支援として総額2.5億円を寄付
- 2026-11-17｜産総研｜溶液を塗って作れる「分子の磁石」を開発
- 2026-11-17｜理研｜溶液を塗って作れる「分子の磁石」を開発
- 2026-11-17｜キオクシア｜AEO制度に基づく「特定輸出者」の承認を取得
- 2026-11-16｜理研｜「注意スイッチ」で環境変化に素早く適応
- 2026-11-16｜富士通｜富士通、炭素除去クレジットとVPPAを活用し、事業拠点の2030年度GHG排出量実質ゼロに向けた取り組みを加速
- 2026-11-16｜imec｜Imec sets up R&D activities in Hokkaido
- 2026-11-16｜NVIDIA｜NVIDIA Introduces Nemotron for Science to Accelerate Discoveries With Agents
- 2026-11-16｜JSR｜Crown Bioscience の株式譲渡契約、合意解約に関するお知らせ
- 2026-11-16｜AMD｜AMD Expands Frontier of Scientific Computing at SC26
- 2026-11-16｜AMD｜AMD Completes Acquisition of World Labs
- 2026-11-14｜理研｜脳オルガノイドを用いた遺伝性てんかんの病態解明
- 2026-11-13｜産総研｜B型、D型肝炎ウイルス感染に対する新たな感染阻害戦略
- 2026-11-13｜パナソニック コネクト｜粉塵や水濡れ、過酷な温度環境にも対応し、現場を止めない堅牢タブレットPC「FZ-G3」登場
- 2026-11-13｜NTTドコモビジネス｜データセンターの排熱を陸上養殖に活用する共同実証プロジェクトを開始
