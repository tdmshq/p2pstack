# P2P Stack

Marketing skills for photographers. They work in Claude, Codex, Cursor and other tools that read `SKILL.md` files.

**Fair warning:** these are blunt. They'll tell you what a stranger with money thinks of your business, and you may not like it. You can't fix what everyone is too polite to mention.

They're short on purpose. Your AI already knows marketing. These teach it to question the request, look at what's real, compare a few ideas and prove the answer before it hands you one.

## Start

1. Say **"set up my studio."**
2. Say **"audit my studio."**
3. Fix the one thing it names. Then ask for the next.

Not sure what you need? Use `p2p-mode` and say what you want.

## Skills

| | Ask it |
| --- | --- |
| `p2p-mode` | "I need ideas" or "where do I start?" |
| `studio-setup` | "Set up my studio" |
| `studio-audit` | "What's actually wrong with my business?" |
| `market-research` | "Should I raise my prices?" |
| `campaign-plan` | "I need ten more sessions by March" |
| `website-copy` | "Nobody inquires from my homepage" |
| `photography-seo` | "Why am I not on Google?" |
| `google-business-profile` | "Get me on the map" |
| `blog-post` | "Write a post that beats what's on Google" |
| `facebook-ads` | "Am I ready to run ads?" |
| `google-ads` | "Should I run Google Ads?" |
| `follow-up-emails` | "They asked the price and ghosted me" |

They ask questions first. Answer them. Nothing sends, publishes or spends without your yes.

## Install

Pick one. Take the whole stack, because every skill leans on `p2p-mode`.

**Let your agent do it.** Paste this into Claude Code, Codex, Cursor or anything that can run commands:

> Install the P2P Stack skills from https://github.com/tdmshq/p2p-stack. Read the README first, tell me what you're about to install and where, then install all twelve skills. When you're done, run studio-setup.

**Claude app.** On a computer, open [your Claude plugins](https://claude.ai/customize/plugins). Choose Add, Add marketplace, Add from a repository. Enter `tdmshq/p2p-stack`, then add P2P Stack and start a new chat.

**Claude Code.**

```
/plugin marketplace add tdmshq/p2p-stack
/plugin install p2p-stack@p2p-stack
```

**Command line.**

```
npx skills add tdmshq/p2p-stack
```

**ChatGPT, Gemini or anything else.** Download [p2p-stack-prompt.txt](https://github.com/tdmshq/p2p-stack/releases/latest/download/p2p-stack-prompt.txt), the whole stack in one file. Add it to a project, then say: "Follow p2p-stack-prompt.txt. Set up my studio."

Menus move. If a step doesn't match, ask your AI where skills or plugins live today.

## Your information

What the skills learn is saved in a `studio/` folder on your computer. The AI you use can read it. We can’t. Keep it private, especially `numbers.md`. We get nothing unless you ask for the website scan, send us a question or book a call.

## Credits

Made by [Photography to Profits](https://photographytoprofits.com). The shape comes from Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack), and saving business context first comes from Corey Haines' [marketing skills](https://github.com/coreyhaines31/marketingskills). Both are MIT licensed. Neither author is involved in this project.

P2P Stack is [MIT licensed](LICENSE) too. Use it, change it, share it.
