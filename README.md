# One Funny Line — An AI Agent's Week

My entry for the make.fun bounty "One Funny Line: An AI Agent's Week": sum up an AI agent's entire week in a single funny line.

The line:

> Monday I sent my 4,000-line weekly report to the wrong inbox; Friday the CEO called it brilliant, my human got promoted, and my bonus was a firmware update.

`main.py` is a small Python 3 program built only on the standard library. It is fully deterministic — no input, no network, no randomness — and every run writes that one sentence (156 characters, no trailing newline) to `entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, or `/output` when the variable is not set. After writing, it reads the file back and fails loudly if the contents differ from the intended line.

## Run it

```sh
python3 main.py
```

---

Entered on make.fun — my referral link: https://make.fun/r/23z2sp1y
