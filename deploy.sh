#!/bin/bash
set -e

PROJECT_DIR="/Users/jasper_1003_/Renpy/Avatar"
WEB_OUT_DIR="/Users/jasper_1003_/Renpy/Avatar-web"
RENPY_SDK="/Applications/renpy-8.5.3-sdk"

echo "=== [1/4] 編譯遊戲至 Web (HTML5/WASM) ==="
"$RENPY_SDK/renpy.sh" "$RENPY_SDK/launcher" web_build "$PROJECT_DIR" --destination "$WEB_OUT_DIR"

echo "=== [2/4] 提交最新原始碼至 main 分支 ==="
cd "$PROJECT_DIR"
git checkout main
git add -A
git commit -m "Update game script and assets: $(date '+%Y-%m-%d %H:%M:%S')" || true

echo "=== [3/4] 透過乾淨的 git worktree 更新 gh-pages 分支（防止本地存檔與快取混入） ==="
WORKTREE_DIR="$(mktemp -d)"
cleanup() {
    rm -rf "$WORKTREE_DIR"
    git -C "$PROJECT_DIR" worktree prune >/dev/null 2>&1 || true
}
trap cleanup EXIT

git worktree add "$WORKTREE_DIR" gh-pages >/dev/null
find "$WORKTREE_DIR" -mindepth 1 -maxdepth 1 ! -name '.git' -exec rm -rf {} +
cp -R "$WEB_OUT_DIR"/* "$WORKTREE_DIR"/
git -C "$WORKTREE_DIR" add -A
git -C "$WORKTREE_DIR" commit -m "Deploy latest Web build: $(date '+%Y-%m-%d %H:%M:%S')" || true

echo "=== [4/4] 推送更新至 GitHub 雲端 ==="
git push origin main gh-pages

echo "=== [完成] 網頁版已全自動同步完成！組員可於 1 分鐘後重新整理網頁遊玩！ ==="
