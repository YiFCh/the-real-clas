# 阶段 4｜政策检索、引用与拒答

[19](lesson-19.md) → [X03](lesson-X03.md) → [20](lesson-20.md) → [21](lesson-21.md) → [22](lesson-22.md) → [23](lesson-23.md) → [24](lesson-24.md) → [S05](lesson-S05.md) → [S06](lesson-S06.md)

**对照实验**　`python -m workbench.compare` 用七题和五篇候选文档分别计首位、前三命中。关键词 4/7、6/7，字符 TF-IDF 4/7、5/7，融合 5/7、7/7，单独重排 5/7、6/7，单独改写 5/7、7/7。改写与融合在这组题上打平。“退货不问运费”仍暴露否定词缺陷。只看前三会掩盖首位错误。

**真实本地推理**　[逐题记录](evidence/rag.jsonl)的三列是首段编号、固定正确证据后通过审核的引用、实际首段经过生成和审核后的引用。按 [18 环境](../workbench/model.md)再开一个本地 llama-server，改用 Docker Hub ai/qwen3-embedding:0.6b 的 Qwen3-Embedding-0.6B-Q8_0.gguf，权重 SHA256 为 06507c7b42688469c4e7298b0a1e16deff06caf291cf0a5b278c308249c3e439。使用 `--embedding --pooling last --alias embedding --host 127.0.0.1 --port 18284 -t 2 -c 2048`，再运行 `python -m workbench.neural`。使用真实 SDK 与两个本机模型，北店仅两份有效资料，四条有答案题首段 4/4，最终引用 4/4。无依据的保修题首段误取 N2，最终拒答 1/1。拒答有程序主题过滤保护，不能归功于模型。固定无证据时不调用模型。绝不外推为生产正确率。

**交付题**　用独立新政策与题集替换样本，保留页码和店铺。换店、失效、同主题冲突、空白页各测一次。把检索错和回答错分别复现，给出人工核对的原句。

**复跑**　仓库根安装 [固定依赖](../requirements.txt)，执行 `python -m reviews.workshop`。逐课实验及行为断言见上方链接。离线回归、可选服务实测和个人表现分别记录。未据自动化或作者检查授分，Windows 实机与无提示换题仍待核验。
