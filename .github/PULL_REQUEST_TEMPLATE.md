## Summary
<!-- Briefly describe what this PR changes and why. -->

## Type of Change
- [ ] Bug fix
- [ ] New feature (sculpture / shader / tool / skill)
- [ ] Documentation update
- [ ] QA / CI improvement

## Verification Checklist
- [ ] `python -m compileall -q -x "(\.venv|node_modules)" _tools` passes with 0 errors
- [ ] If editing `docs/MEDIUM_ARTICLE.md`, `python _tools/qa/audit_medium_article.py docs/MEDIUM_ARTICLE.md` passes (`0 FAILED, 0 WARN`)
- [ ] No secrets, `.env`, OAuth files, or binary `.mp3`/`.wav`/`.mp4` files committed
- [ ] No hardcoded local machine paths (use repo-relative paths)
- [ ] Updated `CHANGELOG.md` (if applicable)
