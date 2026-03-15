# move-ops

## 引越しタスク管理ツール（Streamlit）

PythonのStreamlitを使った、引越しのタスク管理Webアプリです。
役所の手続き、公共料金、荷造り、住所変更の4つのカテゴリーでタスクを管理できます。

### 機能
- 4カテゴリごとのタスク追加・編集・削除・完了管理
- データはローカルJSON（`move_ops/tasks.json`）に保存

### セットアップ
```bash
cd move_ops
pip install -r requirements.txt
```

### 起動方法
```bash
streamlit run app.py
```

### 使い方
1. サイドバーでカテゴリを選択
2. タスクの追加・編集・削除・完了/未完了切替が可能

---
ご要望・不具合はIssueまたはPRでお知らせください。