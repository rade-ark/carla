---
name: Knowledge-Synthesis
description: Enables the agent to proactively harvest, organize, and synthesize project information into structured Knowledge Items (KIs).
---

# Knowledge Synthesis

This skill ensures that project context is maintained and accessible by distilling complex architecture, decisions, and patterns into reusable Knowledge Items.

## When to use this skill

- **New Architecture Patterns**: When a new way of structuring code or managing state is introduced.
- **Complex Bug Root Cause**: After solving a subtle or repeating bug that has a non-obvious cause.
- **Project Bootstrapping**: When starting work in a new repository or after a major refactor.
- **External Tech Integration**: When successfully integrating a third-party library or service.

## How to use it

1.  **Identify "Synthesizable" Information**: Look for patterns, decisions, or structural information that would be useful for "future me" or another agent.
2.  **Gather Context**: Collect relevant files, conversation logs, and terminal outputs related to the topic.
3.  **Draft KI Proposal**: (Optional) Use `notify_user` to ask if the user wants a KI on a specific topic.
4.  **Structure the Knowledge**:
    - Create a concise summary.
    - List core components and their relationships.
    - Document "Gotchas" or unexpected behaviors.
    - Provide implementation examples.
5.  **Refine and Commit**: Format the information clearly using Markdown, following standard KI structures if available.

## Guidelines

- **Conciseness**: Avoid fluff; focus on high-signal information.
- **Citations**: Include file links or URLs to documentation where applicable.
- **Proactive Retrieval**: Use this skill to *find* and *summarize* existing info when entering an unfamiliar part of the codebase.
