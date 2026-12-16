# 开发与防御

- Codex 直接读项目要求、实现、排障、测试、审查和交付。使用现有测试入口和 Git 工作流，按实际结果验证，不为通用开发步骤加载额外技能。
- 明确安全审查时按范围用 Codex Security。整库用 `codex-security:security-scan`，提交与 PR 差异用 `codex-security:security-diff-scan`，第三方技能审查用 `codex-security:check-skills`，修复和验证由当次授权决定。
- Codex 与 OpenAI 用法查 `openai-docs` 与官方资料。平台开发按需用 OpenAI Developers，第三方库查 Context7，公开 GitHub 仓库按需用 DeepWiki。仅传公开库、版本和公开技术问题。
