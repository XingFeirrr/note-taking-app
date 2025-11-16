# note taker

---

# Aim

1.  Improve the app's functionality, including **front-end UI** and back-end **functionality**.
2.  Add GenAI function, etc.
    - Translation, tranlation the content of notes to many other languages
    - Notes Generation, accroding to the key word generate the whole notes
3.  Change local database to cloud database
4.  Deploy project to vercel

# Process

 Processing order:

1.  First use the local database, modify the debugging functions, and ai components
2.  Convert local database to cloud database - supbase
3.  Deploy project to vercel

## Functionality Improvement

1.  Color modification: change the theme color to red by color picker
2.  Add ai auxiliary functions, e.g. auto-generate articles based on keywords.
    a. encode the front-end button, and leave the interface for back-end development
    
    ```python
    // AI辅助弹窗相关逻辑
            function showAiAssistModal() {
                document.getElementById('aiAssistModal').style.display = 'flex';
                document.getElementById('aiKeywordInput').value = '';
                document.getElementById('aiGenResult').textContent = '';
            }
            function hideAiAssistModal() {
                document.getElementById('aiAssistModal').style.display = 'none';
            }
            document.addEventListener('DOMContentLoaded', function() {
                document.getElementById('aiAssistBtn').addEventListener('click', function(e) {
                    e.preventDefault();
                    showAiAssistModal();
                });
                document.getElementById('aiAssistClose').addEventListener('click', function() {
                    hideAiAssistModal();
                });
                document.getElementById('aiAssistModal').addEventListener('click', function(e) {
                    if (e.target === this) hideAiAssistModal();
                });
                document.getElementById('aiGenBtn').addEventListener('click', async function() {
                    const kw = document.getElementById('aiKeywordInput').value.trim();
                    const resultDiv = document.getElementById('aiGenResult');
                    if (!kw) {
                        resultDiv.textContent = '请输入关键词';
                        return;
                    }
                    resultDiv.textContent = 'AI生成中...';
                    // 这里预留接口，实际可调用后端API
                    // 示例：const resp = await fetch('/api/ai-generate', {method:'POST',body:JSON.stringify({keyword:kw}),headers:{'Content-Type':'application/json'}})
                    // const data = await resp.json(); resultDiv.textContent = data.content
                    setTimeout(()=>{ resultDiv.textContent = '【AI生成内容示例】与“'+kw+'”相关的内容...'; }, 1200);
                });
            });
    ```
    
     b. Re-edit back-end code
    
    ```python
    # src/ai_function.py
    
    from src.llm import call_llm_model, model
    
    def generate_ai_content(keyword: str) -> str:
        """
        根据关键词生成AI内容，调用大模型
        """
        messages = [
            {"role": "system", "content": "你是一个高效的AI助手，帮助用户根据关键词生成有用的内容。"},
            {"role": "user", "content": f"请根据以下关键词生成一段有用的内容：{keyword}"}
        ]
        try:
            result = call_llm_model(model, messages)
            return result
        except Exception as e:
            return f"[AI生成失败] {str(e)}"
    
    ```
    
3.  Add ai rewrite function and adjust the layout.
    
    [![image.png](https://i.postimg.cc/P5CVcqS3/image.png)](https://postimg.cc/pmtB5Pbz)

    

## Database conversion

1.  Create cloud database
    
    [![image-1.png](https://i.postimg.cc/sfncrrQ6/image-1.png)](https://postimg.cc/fk9Xc1vm)
    
    [![image-2.png](https://i.postimg.cc/t4GV0S5L/image-2.png)](https://postimg.cc/7fXL0NjV)
    
2.  Get the DATABASE_URL of the database.

[![image-3.png](https://i.postimg.cc/J7yqMFN3/image-3.png)](https://postimg.cc/0rsmCcHr)

3.  Modify local code to match

```python
DATABASE_URL = os.getenv('DATABASE_URL')

if DATABASE_URL:
    # ✅ 云端（Supabase/Postgres）环境
    if DATABASE_URL.startswith("postgresql://"):
        DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+pg8000://")

    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
    logging.info("✅ Using Supabase/Postgres as database (cloud environment).")

else:
    # ✅ 本地开发环境：使用 SQLite
    DB_PATH = os.path.join(ROOT_DIR, 'database', 'app.db')
    if not os.path.exists(os.path.dirname(DB_PATH)):
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{DB_PATH}"
    logging.info(f"💾 Using local SQLite at {DB_PATH}")
```

### Project Deployment

```markdown
note-taking-app/
 ┣ 📁 api/
 ┃ ┗ 📄 index.py             ← Vercel 的入口文件
 ┣ 📁 src/
 ┃ ┣ 📄 main.py              ← Flask 主程序
 ┃ ┣ 📁 routes/
 ┃ ┣ 📁 models/
 ┣ 📄 requirements.txt       ← Python 依赖列表
 ┣ 📄 vercel.json            ← Vercel 构建配置
 ┗ 📄 .env                   ← 本地环境变量（不上传）
```

 Follow the above diagram to complete the configuration

1.  Add index.py file.

```python
# api/index.py
import os
import sys

# 让 "src" 可被导入
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

# 从你的应用里拿到 Flask app（WSGI）
from src.main import app as flask_app

# 关键：把模块级变量命名为 `app`，直接暴露 WSGI callable
app = flask_app
```

2.  Add vercel.json file.

```python
{
  "version": 2,
  "builds": [
    {
      "src": "api/index.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    { "src": "/(.*)", "dest": "api/index.py" }
  ]
}
```

3.  Improve the dependency requirements.txt.

```markdown
# --- Web Framework ---
Flask==3.1.1
flask-cors==6.0.0
Werkzeug==3.1.3
Jinja2==3.1.6
itsdangerous==2.2.0
click==8.2.1
blinker==1.9.0

# --- Database / ORM ---
Flask-SQLAlchemy==3.1.1
SQLAlchemy==2.0.41
psycopg2-binary==2.9.6
greenlet==3.2.4

# --- Environment / Config ---
python-dotenv==1.1.1
typing_extensions==4.14.0
MarkupSafe==3.0.2

# --- AI / External APIs ---
openai==1.107.3
```

4.  Modify src/main.py and other files to match.

```python
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    if app.static_folder is None:
        return "Static folder not configured", 404

    full_path = os.path.join(app.static_folder, path)
    if path != "" and os.path.exists(full_path):
        return send_from_directory(app.static_folder, path)

    index_path = os.path.join(app.static_folder, 'index.html')
    if os.path.exists(index_path):
        return send_from_directory(app.static_folder, 'index.html')

    return "index.html not found", 404
```

5.  Configure environment variables in the vercel platform and deploy for debugging.

[![image-4.png](https://i.postimg.cc/j5ByDsHD/image-4.png)](https://postimg.cc/Kkr1Vhsb)

## Challenges

### Functionality modification issues:

1.  Repeated saving of the same note
    1. **Add save lock (`isSaving`):** Initialize `this.isSaving = false` in `constructor` `.`
    2. **Check before saving**: check `this.isSaving` at the start of the `saveNote` function, return and prompt the user if saving is in progress
    3. **Save process management**: set `this.isSaving = true` at the start of saving, reset to `false` in the `finally` block when saving is complete (whether it succeeds or fails)

```html
 class NoteTaker {
            constructor() {
                this.notes = [];
                this.currentNote = null;
                this.isLoading = false;
                this.isSaving = false; // 防止重复保存
                this.originalContent = null; // 用於儲存原始內容以便還原
                this.init();
            }
```

### Database issues:

1.  ipv4-ipv6

[![image-5.png](https://i.postimg.cc/VkznrZCv/image-5.png)](https://postimg.cc/BXwXRgNf)

 Selecting a direct connection in supabase does not support ipv4, and the github workspace only supports ipv4 URLs, so it doesn't work

 a. You can instead use a transactional connection or a connection pool connection

[![image-6.png](https://i.postimg.cc/SKvMPytG/image-6.png)](https://postimg.cc/xkL8JSQk)

 b. Or use vpn, deploy the project locally and forward using ipv6

[![image-7.png](https://i.postimg.cc/yxF3W0YC/image-7.png)](https://postimg.cc/Zv55MBdw)

2.  Database matching issues
    
     At the very beginning, an error occurs when the supabaase attribute is of a different type than the attribute value in the program, and the program cannot be started properly Modify statement:
    
    ```sql
    BEGIN;
    ALTER TABLE note
      ALTER COLUMN created_at DROP DEFAULT,
      ALTER COLUMN updated_at DROP DEFAULT;
    
    ALTER TABLE note
      ALTER COLUMN created_at TYPE timestamptz
        USING (CASE WHEN created_at IS NULL THEN NULL
                    ELSE ((current_date::timestamp + created_at::time) AT TIME ZONE 'UTC') END),
      ALTER COLUMN updated_at TYPE timestamptz
        USING (CASE WHEN updated_at IS NULL THEN NULL
                    ELSE ((current_date::timestamp + updated_at::time) AT TIME ZONE 'UTC') END);
    
    ALTER TABLE note
      ALTER COLUMN created_at SET DEFAULT now(),
      ALTER COLUMN updated_at SET DEFAULT now();
    COMMIT;
    
    ```
    

### Deployment Issue:

1.  Dependency installation fails. modifyrequirement
    
     The error is reported as follows:
    
    - Failed to run "pip3.12 install ... psycopg2-binary" Error: pg_config executable not found.
    - Error: Function Runtimes must have a valid version, for example `now-php@1.0.0`
    - OSError: [Errno 30] Read-only file system: '/var/task/database'
    - Traceback (most recent call last): File "/var/task/vc__handler__python.py", line 242, in <module> if not issubclass(base, BaseHTTPRequestHandler): TypeError: issubclass() arg 1 must be a class
    
     Requirement, vercel.json, api.py configuration and formatting errors, after changing the matching format, it works fine.
    
2.  Environment variable setting problem, api setting and obtaining.
    
    [![image-8.png](https://i.postimg.cc/mgZ12cvM/image-8.png)](https://postimg.cc/nC5h3Lcc)
    
     The cloud deployment platform will only search DATABASE_URL, but not SUPABASE_URL. After changing SUPABASE_URL to DATABASE_URL in the code, it is successfully deployed.
    

## Takeaways

1.  Learned the entire process of setting up and **deployinga cloud database**, see the process section for details.
2.  Learn to use git to manage code
    1.  Use git commands to upload code, synchronize deployment, and record changes.
        
        ```sql
        git add.
        git commit -m"xxx"
        git push
        ```
        
    2.  Used git branching to test and implement branching deployments to detect problems.
        
        [![image-9.png](https://i.postimg.cc/sXWv05WF/image-9.png)](https://postimg.cc/tZXqsZDD)
        
        [![image-10.png](https://i.postimg.cc/44zY6bsk/image-10.png)](https://postimg.cc/rzwyc4DQ)
        
3.  Learned about flask and cloud database integration postgresql://user:password@host:port/database using strings like this to connect to remote databases, and using SQLAIhchemy to dynamically switch between local SQLite and cloud Supabase.
4.  Understanding the difference between "traditional server" and "Serverless" deployments.
    - Flask needs to manually run and maintain server processes locally or in the cloud.
    - Vercel uses **Serverless (serverless architecture)** to start function instances on demand
    - Flask projects **run** as **functions** (exposing apps via api/index.py), adapting to cloud environments.
5.  Learning about the importance and security of environment variables
    - The role of .env files in local development;
    - Learning to configure sensitive variables in the Vercel console instead of hard-coding them in code
6.  Improved troubleshooting and log analysis skills
    
     After multiple deployment failures, locate the problem by reading **Vercel Build Logs** and understand errors such as:
    
    - Failed to run "pip3.12 install ... psycopg2-binary" Error: pg_config executable not found.
    - Error: Function Runtimes must have a valid version, for example `now-php@1.0.0`
    - OSError: [Errno 30] Read-only file system: '/var/task/database'
    - Traceback (most recent call last): File "/var/task/vc__handler__python.py", line 242, in <module> if not issubclass(base, BaseHTTPRequestHandler): TypeError: issubclass() arg 1 must be a class
    
     and requirements, main.py, and vercel.json until the deployment is successful.
