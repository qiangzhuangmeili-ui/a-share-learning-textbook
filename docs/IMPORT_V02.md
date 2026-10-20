# 导入完整V0.2包（下一步）

当前仓库已经通过GitHub创建，但在创建时不自动拥有你的本地V0.2 ZIP。完整57文件需从此前下载的 `stock-learning-platform-starter-v0.2.zip` 导入。

建议的安全流程（在自己的电脑上执行）：
1. 克隆本私有仓库：`gh repo clone qiangzhuangmeili-ui/a-share-learning-textbook`。
2. 新建分支 `git checkout -b import/starter-v0.2`。
3. 解压下载的ZIP。压缩包内有 `a-share-learning-textbook/` 根文件夹；将**里面的文件及隐藏目录 .github/**复制进克隆仓库根目录。
4. 先检查 `git status`，不要把个人文件或token提交。
5. 执行 `python scripts/validate_curriculum.py`。通过后 `git add .`，`git commit -m "Import V0.2 textbook starter"`，`git push -u origin import/starter-v0.2`。
6. 用 `gh pr create --base main --head import/starter-v0.2 --title "Import full V0.2 curriculum starter"` 创建PR，审查后再合并。

注意：完整包中的 README.md、PROJECT_PLAN.md 和部分角色Prompt会覆盖现有Bootstrap文档，应先做差异比较，保留当前新增的 AGENTS.md、docs/PROJECT_WORKFLOW.md 等操作制度；冲突必须人工确认。原始文件仍可从先前对话下载，不必重复生成。

如果ChatGPT连接可以读取完整ZIP文件的字节，或者ZIP已放在授权电脑上，可以交由AI执行以上流程，但执行完必须实际读取远端目录验证。
