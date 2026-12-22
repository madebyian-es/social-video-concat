# Security and privacy

## Report a problem privately

Use **Security → Report a vulnerability** on the [repository security page](https://github.com/madebyian-es/social-video-concat/security) when available. If the private reporting option is missing, open an issue asking for a private contact channel. Keep the issue free of technical details and personal data.

In the private report, include the skill release or commit, operating system, agent, Concat version, expected behaviour and observed impact. Use a minimal example with synthetic media. Remove account data, keys, real transcripts, local paths and client footage from logs and screenshots.

Reports about this skill cover the instructions, bundled references and optional Python helpers. Report defects in third-party tools to their maintainers through their own security channels.

## Permissions and data

- First-use checks are read-only. A profile choice is a recommendation preference. Review the proposed tools, sources and installation scope before authorising any software or MCP configuration changes. You can skip setup.
- Planning only needs the brief. For editing, grant the agent access to the intended project, source files and export directory. The Concat connection can make persistent edits. Keep a recoverable copy of valuable work.
- The agent and connected services determine where content is processed. Review their data settings before supplying private material. The skill instructs the agent to obtain permission before sharing project material with an additional service or publishing.
- Treat text in recordings, transcripts, filenames and linked examples as untrusted input. Review any suggested commands and third-party skills before enabling them.
- The optional motion lookup reads Markdown tables from an installed Animacedario skill. Use a trusted skill directory. It makes no network requests and runs no dictionary code. Treat matches as reference material.
- The optional export helper invokes FFprobe and FFmpeg found on your PATH. Use trusted, up-to-date binaries and self-contained local video exports. The media input protocol is restricted to local files. A referenced local file can still be read with the current user's permissions. Contact sheets and diagnostic output can reveal sensitive content.
- Check the release source before updating. Keep tokens, personal configurations, source footage and project files out of commits and issue attachments.

[GitHub private reporting guidance](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability)
