# AI DataFlow 项目说明

作者: Brisa Liu  
邮箱: holasoybrisa666@gmail.com  

## 一、项目简介
AI DataFlow 是一个基于 Flask + PostgreSQL + n8n + Google Sheets 的智能数据流演示项目。  
它可以自动对客户输入内容进行摘要、情绪分类、关键词提取，并将结果保存到数据库和 Google 表格中。

## 二、项目功能
1. 输入客户消息，自动生成摘要与情绪分析结果  
2. 使用 OpenAI API 进行自然语言理解  
3. 通过 SQLAlchemy 存储数据到 PostgreSQL 数据库  
4. 自动触发 n8n Webhook，将分析结果同步到 Google Sheets  
5. 可视化前端界面，实时显示 AI 分析结果  
6. 管理后台支持数据检索与导出 CSV（可选扩展）

## 三、项目结构
```
ai_dataflow_starter/
 ├─ app.py                # 主程序入口
 ├─ services/             # 数据库与 AI 服务逻辑
 ├─ templates/            # 前端 HTML 模板
 ├─ static/               # CSS / JS 静态资源
 ├─ screenshots/          # 截图文件夹
 ├─ requirements.txt      # 依赖库清单
 ├─ .env.example          # 环境变量示例文件
 ├─ README_CN.md          # 中文说明文档
 └─ README_EN.md          # 英文说明文档
```

## 四、运行方式
1. 克隆项目
   ```bash
   git clone https://github.com/yourname/ai-dataflow-starter.git
   cd ai-dataflow-starter
   ```

2. 安装依赖
   ```bash
   pip install -r requirements.txt
   ```

3. 创建 .env 文件，配置以下变量
   ```bash
   OPENAI_API_KEY=你的API密钥
   DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/aidataflow
   N8N_WEBHOOK_URL=https://example.n8n.cloud/webhook/ai-data-incoming
   ```

4. 启动 Flask 应用
   ```bash
   python app.py
   ```

5. 打开浏览器访问 http://127.0.0.1:5000

## 五、截图展示

## 项目文件结构
![项目结构](screenshots/project_structure.png)

## 系统界面
![系统界面](screenshots/frontend_analysis_ui.png)

##  服务运行
![Flask 运行](screenshots/flask_backend_running.png)

## n8n 自动化流程
![n8n 自动化流程](screenshots/n8n_workflow_success.png)

## Google Sheet 数据同步
![Google Sheet 同步](screenshots/google_sheet_sync.png)

## 前端分析界面
![分析界面](screenshots/frontend_analysis_ui.png)

## PostgreSQL 数据库监控
![PostgreSQL 监控](screenshots/postgres_dashboard.png)


## 六、技术栈
- Flask  
- PostgreSQL + SQLAlchemy  
- OpenAI API  
- n8n + Google Sheets  
- HTML + CSS + JS  

## 七、后续计划
- 增加管理后台（Flask-Admin）  
- 添加可视化图表（Plotly）  
- 实现异常告警推送（Slack / Telegram）  
- 支持多环境部署（Staging + Production）
