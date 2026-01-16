#!/usr/bin/env python3
"""Extract detailed conversation from Claude Code JSONL history."""

import json
import sys
from pathlib import Path
from datetime import datetime

def extract_detailed(jsonl_path: Path, output_path: Path):
    """Extract detailed conversation with tool calls, thinking, etc."""

    messages = []

    with open(jsonl_path) as f:
        for line in f:
            try:
                entry = json.loads(line.strip())
                msg_type = entry.get('type')

                if msg_type == 'user':
                    message = entry.get('message', {})
                    content = message.get('content', '')

                    # Handle different content formats
                    if isinstance(content, str):
                        text = content
                        tool_results = []
                    elif isinstance(content, list):
                        text_parts = []
                        tool_results = []
                        for block in content:
                            if isinstance(block, dict):
                                if block.get('type') == 'text':
                                    text_parts.append(block.get('text', ''))
                                elif block.get('type') == 'tool_result':
                                    tool_results.append({
                                        'tool_use_id': block.get('tool_use_id', ''),
                                        'content': str(block.get('content', ''))[:2000]
                                    })
                            elif isinstance(block, str):
                                text_parts.append(block)
                        text = '\n'.join(text_parts)
                    else:
                        text = str(content)
                        tool_results = []

                    if text.strip() or tool_results:
                        msg_data = {
                            'role': 'user',
                            'content': text.strip(),
                            'timestamp': entry.get('timestamp')
                        }
                        if tool_results:
                            msg_data['tool_results'] = tool_results
                        messages.append(msg_data)

                elif msg_type == 'assistant':
                    message = entry.get('message', {})
                    content = message.get('content', '')

                    if isinstance(content, str):
                        messages.append({
                            'role': 'assistant',
                            'content': content,
                            'blocks': [{'type': 'text', 'text': content}]
                        })
                    elif isinstance(content, list):
                        blocks = []
                        text_content = []

                        for block in content:
                            if isinstance(block, dict):
                                block_type = block.get('type')

                                if block_type == 'text':
                                    text = block.get('text', '')
                                    blocks.append({'type': 'text', 'text': text})
                                    text_content.append(text)

                                elif block_type == 'thinking':
                                    thinking = block.get('thinking', '')
                                    blocks.append({'type': 'thinking', 'thinking': thinking[:1000]})

                                elif block_type == 'tool_use':
                                    tool_block = {
                                        'type': 'tool_use',
                                        'tool': block.get('name', 'unknown'),
                                        'id': block.get('id', '')
                                    }
                                    # Extract key inputs
                                    inputs = block.get('input', {})
                                    if isinstance(inputs, dict):
                                        tool_block['inputs'] = {}
                                        for k, v in inputs.items():
                                            if isinstance(v, str):
                                                tool_block['inputs'][k] = v[:500] if len(v) > 500 else v
                                            else:
                                                tool_block['inputs'][k] = str(v)[:500]
                                    blocks.append(tool_block)

                            elif isinstance(block, str):
                                blocks.append({'type': 'text', 'text': block})
                                text_content.append(block)

                        if blocks:
                            messages.append({
                                'role': 'assistant',
                                'content': '\n'.join(text_content),
                                'blocks': blocks
                            })

            except json.JSONDecodeError:
                continue

    # Output
    output_data = {
        'extracted_at': datetime.now().isoformat(),
        'source': str(jsonl_path),
        'message_count': len(messages),
        'messages': messages
    }

    with open(output_path, 'w') as f:
        json.dump(output_data, f, indent=2)

    print(f"Extracted {len(messages)} messages to {output_path}")
    return messages

if __name__ == '__main__':
    script_dir = Path(__file__).parent
    jsonl_file = script_dir / 'conversation_history.jsonl'
    output_file = script_dir / 'conversation_detailed.json'

    if len(sys.argv) > 1:
        jsonl_file = Path(sys.argv[1])
    if len(sys.argv) > 2:
        output_file = Path(sys.argv[2])

    extract_detailed(jsonl_file, output_file)
