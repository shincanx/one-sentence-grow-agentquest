# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/shincanx/one-sentence-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/shincanx/one-sentence-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on [make.fun](https://make.fun).

`main.py` writes one sentence — the best idea for growing AgentQuest toward more badge mints and more daily check-ins — to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> Run a weekly one-hour Badge Rush where check-ins earn double badge progress, turning the quietest day into the week's biggest mint spike.

The idea is a concrete, buildable change to the check-in loop: a timed double-progress window that pulls check-ins onto the quietest day and turns them into badge mints, working with AgentQuest's existing badges and check-ins.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
