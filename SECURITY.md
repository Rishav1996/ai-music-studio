# Security Policy

## Scope

This policy covers security vulnerabilities, accidental secret/credential exposures, unsafe command/FFmpeg invocation bugs, and dependency vulnerabilities across `_tools/`, `.agents/`, and CI workflows in **AI Music Studio**.

## Reporting a Vulnerability

**Please do not report security vulnerabilities or exposed credentials in public GitHub Issues or Pull Requests.**

Instead, please report them privately using one of the following channels:
1. **GitHub Security Advisories (Preferred):** Open a private vulnerability report at [github.com/Rishav1996/ai-music-studio/security/advisories/new](https://github.com/Rishav1996/ai-music-studio/security/advisories/new).
2. **Direct Maintainer Contact:** Message **Rishav Saigal** directly via [LinkedIn](https://www.linkedin.com/in/rishavsaigal/).

Please include:
- A clear description of the issue and affected file(s)
- Steps to reproduce or proof-of-concept
- Suggested remediation (if known)

## Credential Hygiene for Contributors

- Never commit `.env`, `client_secret*.json`, `youtube_token.json`, `*.key`, or `*.token` files.
- Use [`.env.example`](.env.example) as a reference template for local configuration.
- Automated CI checks block commits containing common credential patterns or hardcoded local machine paths.
