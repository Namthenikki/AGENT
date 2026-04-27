#!/usr/bin/env python3
"""
Daily Reflection Tree — CLI Agent
Loads reflection-tree.json and walks the employee through the session.
No LLM calls at runtime. Pure deterministic tree traversal.
"""

import json
import sys
import os
import time


def load_tree(path):
    with open(path, encoding="utf-8") as f:
        nodes = json.load(f)
    return {n["id"]: n for n in nodes}


def get_dominant(signals, axis):
    if axis == "axis1":
        a = signals.get("axis1_internal", 0)
        b = signals.get("axis1_external", 0)
        return "internal" if a >= b else "external"
    elif axis == "axis2":
        a = signals.get("axis2_contribution", 0)
        b = signals.get("axis2_entitlement", 0)
        return "contribution" if a >= b else "entitlement"
    elif axis == "axis3":
        a = signals.get("axis3_altrocentric", 0)
        b = signals.get("axis3_self", 0)
        return "altrocentric" if a >= b else "self-centric"
    return "unknown"


def check_condition(cond, state):
    if cond.startswith("answer="):
        vals = [v.strip() for v in cond[7:].split("|")]
        return state["last_answer"] in vals
    if ".dominant=" in cond:
        parts = cond.split(".dominant=")
        axis = parts[0].strip()
        expected = parts[1].strip()
        return get_dominant(state["signals"], axis) == expected
    if cond.startswith("signal:"):
        part = cond[7:]
        if ">=" in part:
            key, n = part.split(">=")
            return state["signals"].get(key.strip(), 0) >= int(n.strip())
    return False


def resolve_text(text, state):
    for node_id, answer in state["answers"].items():
        text = text.replace("{" + node_id + ".answer}", answer)
    for axis in ["axis1", "axis2", "axis3"]:
        dom = get_dominant(state["signals"], axis)
        text = text.replace("{" + axis + ".dominant}", dom)
    return text


def get_next(node, state):
    # Fixed target (non-branching nodes)
    if node.get("target"):
        return node["target"], None
    # Routing rules (decision nodes)
    for rule in node.get("routing", []):
        if check_condition(rule.get("condition", ""), state):
            return rule["target"], rule.get("signal")
    # Fallback: last rule
    routing = node.get("routing", [])
    if routing:
        last = routing[-1]
        return last["target"], last.get("signal")
    return None, None


def slow_print(text, delay=0.016):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def hr(char="─", width=54):
    print("\n" + char * width)


def run(tree_path):
    tree = load_tree(tree_path)
    state = {
        "answers": {},
        "signals": {},
        "last_answer": "",
        "path": []
    }

    current_id = "START"

    while current_id:
        node = tree.get(current_id)
        if not node:
            print(f"\n[Error: node '{current_id}' not found in tree]")
            break

        state["path"].append(current_id)
        ntype = node["type"]
        text = resolve_text(node.get("text", ""), state)

        # ── start ──────────────────────────────────────────
        if ntype == "start":
            hr("─")
            slow_print(f"\n  {text}\n")
            time.sleep(0.5)
            next_id, sig = get_next(node, state)
            current_id = next_id

        # ── question ───────────────────────────────────────
        elif ntype == "question":
            hr("─")
            slow_print(f"\n  {text}\n")
            opts = node.get("options", [])
            for i, opt in enumerate(opts, 1):
                print(f"  {i}.  {opt}")
            print()

            selected = None
            while selected is None:
                try:
                    raw = input("  → ").strip()
                    idx = int(raw) - 1
                    if 0 <= idx < len(opts):
                        selected = opts[idx]
                    else:
                        print(f"  Please enter a number between 1 and {len(opts)}.")
                except ValueError:
                    print("  Please type a number.")
                except (EOFError, KeyboardInterrupt):
                    print("\n\n  Session ended early. See you tomorrow.")
                    return

            state["answers"][current_id] = selected
            state["last_answer"] = selected

            if node.get("signal"):
                sig_key = node["signal"]
                state["signals"][sig_key] = state["signals"].get(sig_key, 0) + 1

            next_id, sig = get_next(node, state)
            current_id = next_id

        # ── decision ───────────────────────────────────────
        elif ntype == "decision":
            next_id, sig = get_next(node, state)
            if sig:
                state["signals"][sig] = state["signals"].get(sig, 0) + 1
            current_id = next_id

        # ── reflection ─────────────────────────────────────
        elif ntype == "reflection":
            hr("─")
            slow_print(f"\n  ✦  {text}\n")
            try:
                input("     [Press Enter to continue]")
            except (EOFError, KeyboardInterrupt):
                pass
            next_id, sig = get_next(node, state)
            current_id = next_id

        # ── bridge ─────────────────────────────────────────
        elif ntype == "bridge":
            hr("·")
            slow_print(f"\n  {text}\n")
            time.sleep(1.0)
            next_id, sig = get_next(node, state)
            current_id = next_id

        # ── summary ────────────────────────────────────────
        elif ntype == "summary":
            hr("═")
            slow_print(f"\n  {text}\n")
            hr("═")
            try:
                input("\n  [Press Enter to finish]")
            except (EOFError, KeyboardInterrupt):
                pass
            next_id, sig = get_next(node, state)
            current_id = next_id

        # ── end ────────────────────────────────────────────
        elif ntype == "end":
            hr("─")
            slow_print(f"\n  {text}\n")
            break

        else:
            # Unknown type — skip forward
            next_id, sig = get_next(node, state)
            current_id = next_id


if __name__ == "__main__":
    default_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "..", "tree", "reflection-tree.json"
    )
    tree_path = sys.argv[1] if len(sys.argv) > 1 else default_path

    if not os.path.exists(tree_path):
        print(f"Tree file not found: {tree_path}")
        print("Usage: python agent.py [path/to/reflection-tree.json]")
        sys.exit(1)

    run(tree_path)
