# adu-batch

免费算力批处理仓：GitHub Actions 跑转写/转码，产物走 Artifact 中转。

## Workflow
- `transcribe`：音频/视频直链 → faster-whisper 转写 → SRT+TXT
- `transcode`：视频直链 → 1080p/720p/压缩/抽帧(frames 验脸)

触发：Actions 页手动 Run workflow 填直链；或 Cloudflare Cron 经 repository_dispatch 触发。
密钥只放仓库 Secrets，代码和日志公开（公开仓不限 Actions 分钟）。

## 启用步骤（等老板 GitHub 授权后）
1. 本机 `gh auth login`（老板浏览器点授权）
2. `gh repo create adu-batch --public --source ~/workspace/adu-batch --push`
3. Actions 页手动跑一次 transcode 小文件实测
