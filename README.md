# Codex Website Skills

Website workflow and five design skills for Codex.

## Cloud setup

For a configurable Codex Cloud environment, put this command in the setup script and save the environment for future chats.

```sh
curl -fsSL https://raw.githubusercontent.com/dimokayt-ai/codex-website-skills/main/bootstrap.sh | bash
```

The installer copies missing skills to ~/.agents/skills and appends the website workflow to ~/.codex/AGENTS.md (or CODEX_HOME/AGENTS.md). Existing skills and instructions are preserved. Start a new chat to check discovery. The built-in Default environment may not support editable setup scripts.

## Repository use

AGENTS.md and .agents/skills are also available directly when this repository is checked out. Run python3 setup.py to install them into the current user's home directory.

## Sources

- Hallmark https://github.com/Nutlope/hallmark
- Frontend Design https://github.com/anthropics/skills
- Unslop https://github.com/heydamir/unslop
- Motion Design https://github.com/LottieFiles/motion-design-skill
- Impeccable https://github.com/pbakaus/impeccable

Upstream licenses and attribution are retained in the skill directories.