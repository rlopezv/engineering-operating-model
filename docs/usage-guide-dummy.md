# Usage Guide (Very Beginner Friendly)

## What is this?
This is a repository workspace for two parallel outputs:

1. a whitepaper
2. an implementation blueprint

## Step 1 — unzip the file
Extract the ZIP anywhere on your computer.

## Step 2 — open the folder
Open the extracted folder in VS Code.

## Step 3 — open the checkpoint
Read:

`checkpoints/engineering-operating-model-baseline-v1.md`

This is the baseline model.

## Step 4 — choose your workstream
If you want to write the conceptual document, use the files under:

`whitepaper/`

If you want to design the practical implementation, use the files under:

`implementation/`

## Step 5 — use the prompts
Open the files in:

`prompts/`

Copy the appropriate one into a new conversation.

## Step 6 — optional devcontainer
If VS Code offers “Reopen in Container”, accept it.

## Step 7 — test the scripts folder
Run:

```bash
python scripts/utils/hello.py
```

## Step 8 — optional bootstrap
Run:

```bash
python scripts/generators/bootstrap_workspace.py
```
