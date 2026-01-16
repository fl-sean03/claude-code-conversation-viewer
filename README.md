# Claude Code Conversation Viewer

A standalone HTML viewer for exploring and reviewing Claude Code conversation exports. Built to document AI-assisted development sessions with full visibility into the conversation flow, tool usage, and thinking processes.

## Features

- **Drag & Drop Interface** - Simply drop any Claude Code conversation JSON file to view it
- **Message Type Distinction** - Clear visual separation between:
  - **User Messages** (teal) - Human input, prominently styled
  - **Claude Messages** (purple) - AI responses with tool calls
  - **Tool Output** (green) - Results from Claude's tool executions
- **Interactive Controls**:
  - Filter by message type (User/Assistant/All)
  - Toggle visibility of tool calls, thinking blocks, and tool outputs
  - Expand/Collapse all messages
  - Full-text search across conversation
- **Statistics Dashboard** - Message counts, tool call metrics at a glance
- **Responsive Design** - Works on desktop and mobile

## Usage

1. Open `viewer.html` in any modern web browser
2. Drag and drop a conversation JSON file onto the drop zone (or click to browse)
3. Use the controls to filter and navigate the conversation

## Supported JSON Formats

The viewer accepts JSON files in two formats:

```json
// Format 1: Object with messages array
{
  "messages": [
    { "role": "user", "content": "..." },
    { "role": "assistant", "content": "...", "blocks": [...] }
  ]
}

// Format 2: Direct array of messages
[
  { "role": "user", "content": "..." },
  { "role": "assistant", "content": "..." }
]
```

## Extracting Conversations from Claude Code

Use `extract_detailed.py` to convert Claude Code's JSONL history format to the viewer-compatible JSON:

```bash
python extract_detailed.py /path/to/conversation_history.jsonl output.json
```

Or run it in the same directory as `conversation_history.jsonl`:

```bash
python extract_detailed.py
```

## Background

This viewer was created during a Claude Code session focused on setting up molecular dynamics simulations for hydrated alumina surfaces at various pH levels. The session involved:

- Configuring LAMMPS simulation scripts for pH 2, 5, 8, 10, and 12 conditions
- Implementing a two-phase equilibration protocol to prevent surface proton dissociation
- Running validation gates (L0-L3) for simulation correctness
- Packaging deployment scripts for HPC submission

The need to document and review this complex multi-step workflow led to building this general-purpose conversation viewer.

## Files

| File | Description |
|------|-------------|
| `viewer.html` | Standalone HTML viewer (no dependencies) |
| `extract_detailed.py` | Python script to extract conversations from Claude Code JSONL |
| `conversation_detailed.json` | Example extracted conversation |
| `conversation_history.jsonl` | Raw Claude Code session data |

## License

MIT License - Feel free to use, modify, and distribute.
