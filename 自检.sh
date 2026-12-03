#!/bin/bash
echo "============================================"
echo "   AI 编程智能体实验 - 一键自检 (Mac/Linux)"
echo "============================================"
echo ""
echo "[1/3] 跑测试（看现在是红的还是绿的）"
python3 -m unittest -v 2>&1 || python -m unittest -v
echo ""
echo "[2/3] 看 git 状态（clean=没被改动 / 有文件名=AI 改过）"
git status --short
echo "(上面空白 = 工作区干净)"
echo ""
echo "[3/3] 看 diff（红色删、绿色加 = AI 到底改了什么）"
git diff
echo ""
echo "============================================"
