#!/bin/bash

# 项目初始化脚本
set -e

echo "🚀 开始初始化 Custom Agent Platform 项目..."

# 1. 后端依赖安装
echo "📦 安装后端依赖..."
cd /root/.openclaw/workspace/custom-agent-platform/backend
source venv/bin/activate
pip install --upgrade pip
pip install fastapi uvicorn litellm agency-swarm python-multipart python-dotenv
pip freeze > requirements.txt
echo "✅ 后端依赖安装完成"

# 2. 创建后端目录结构
echo "📁 创建后端目录结构..."
mkdir -p app/{routers,models,services,core}
touch app/__init__.py
touch app/routers/__init__.py
touch app/models/__init__.py
touch app/services/__init__.py
touch app/core/__init__.py
echo "✅ 后端目录结构创建完成"

# 3. 前端初始化
echo "⚛️ 初始化前端项目..."
cd /root/.openclaw/workspace/custom-agent-platform
mkdir -p frontend
cd frontend
echo "my-app" | npx create-next-app@14 my-app --typescript --tailwind --eslint --app --src-dir --import-alias "@/*" --use-npm --yes
mv my-app/* . 2>/dev/null || true
mv my-app/.* . 2>/dev/null || true
rmdir my-app 2>/dev/null || true
echo "✅ 前端项目初始化完成"

# 4. 安装前端依赖
echo "📦 安装前端依赖..."
npm install next-themes @radix-ui/react-dropdown-menu @radix-ui/react-slot class-variance-authority clsx tailwind-merge lucide-react
echo "✅ 前端依赖安装完成"

# 5. 创建 .gitignore
echo "📝 创建 .gitignore..."
cat > /root/.openclaw/workspace/custom-agent-platform/.gitignore << 'EOF'
# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.pnpm-debug.log*
.next/
out/

# Python
venv/
__pycache__/
*.py[cod]
*$py.class
.Python
*.so
.pytest_cache/
.coverage
htmlcov/

# Environment
.env
.env.local
.env.*.local

# IDE
.idea/
.vscode/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Logs
logs/
*.log

# Build
dist/
build/
EOF
echo "✅ .gitignore 创建完成"

echo "🎉 项目初始化完成！"
echo ""
echo "📁 项目结构："
echo "  /root/.openclaw/workspace/custom-agent-platform/"
echo "    ├── backend/         # FastAPI后端"
echo "    │   ├── venv/        # Python虚拟环境"
echo "    │   ├── app/         # 应用代码"
echo "    │   └── requirements.txt"
echo "    ├── frontend/        # Next.js前端"
echo "    │   ├── src/         # 源代码"
echo "    │   ├── public/      # 静态资源"
echo "    │   └── package.json"
echo "    └── .gitignore       # Git忽略文件"
echo ""
echo "🚀 启动命令："
echo "  后端: cd backend && source venv/bin/activate && uvicorn app.main:app --reload"
echo "  前端: cd frontend && npm run dev"