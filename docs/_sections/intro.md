## How did we get here?

```{revealjs-section}
:data-background-color: "#0e1b3d"
```

### A very short timeline

::::{container} timeline
:::{container}
**2022**

[ChatGPT](https://openai.com/index/chatgpt/) brings chatbots to everyone
:::
:::{container}
**2023–24**

Assistants in [search](https://blog.google/products/search/generative-ai-google-search-may-2024/), [email and office tools](https://blogs.microsoft.com/blog/2023/03/16/introducing-microsoft-365-copilot-your-copilot-for-work/)
:::
:::{container}
**2025**

First agents: they plan and act, but are [unreliable](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
:::
:::{container}
**Dec 2025**

Three new top models in a month: agents start to <span class="mark">[really work](https://medium.com/@NMitchem/something-flipped-in-december-423e8b808262)</span>
:::
:::{container}
**2026**

Agents in our [daily work](https://hbr.org/2026/07/research-how-ai-agents-broaden-the-scope-of-knowledge-work); AI helps [prove theorems](https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers)
:::
::::

```{revealjs-notes}
Late 2025, the jump: Gemini 3 Pro, Claude Opus 4.5 and GPT-5.2 came out within about 24 days (Nov-Dec 2025). Before that, a METR trial (Feb-Jun 2025) found experienced developers were 19% slower with AI tools, while believing they were 20% faster. Andrej Karpathy, who had called agent hype "exaggerated" in October 2025, wrote in early 2026: "Coding agents basically didn't work before December and basically work since". He went from writing 80% of his code by hand in November to 80% by agents in December. By February 2026 about 4% of public GitHub commits came from Claude Code (SemiAnalysis). Costs: CircleCI saw 59% more workflow runs but build success fell to 70.8%, a five-year low. Sources: https://medium.com/@NMitchem/something-flipped-in-december-423e8b808262 and https://newsletter.semianalysis.com/p/claude-code-is-the-inflection-point
2026: agents spread beyond coding into general office work (HBR, July 2026: workers move from doing tasks to supervising agents). https://hbr.org/2026/07/research-how-ai-agents-broaden-the-scope-of-knowledge-work
End of 2026, AI and mathematical proofs:
- Navier–Stokes: on 8 Sep 2026 OpenAI claimed a solution to Navier–Stokes existence and smoothness (with a smooth external force). Priority was disputed: Buckmaster and Alpöge had announced related human results hours earlier. On 6 Oct 2026 OpenAI released 722 manuscripts on open problems (the "mathocalypse"). 3 were retracted within a day and 14 revised; mathematicians question validity, readability and the way they were released. https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers
- Generalized Riemann hypothesis: on 20 Nov 2026 Levent Alpöge (Anthropic) posted a proof developed with Claude, formalised in Lean (about 17 million lines). Checked in Lean by other mathematicians and endorsed by the Lean FRO and Mathlib, but not yet fully understood by humans. https://en.wikipedia.org/wiki/Generalized_Riemann_hypothesis
- P vs NP: NOT solved. In Oct 2026 OpenAI and Anthropic models produced Lean-verified proofs that the Exponential Time Hypothesis is false (an algorithm for 3-SAT that beats exponential time). Cryptography is not broken: RSA and elliptic curves rest on other problems, and the speed-up only matters for inputs far too large for any computer. Cryptographers will still study the new techniques. https://codanics.com/did-ai-solve-p-vs-np/
- Tie-in with the talk: these proofs arrive faster than mathematicians can read and understand them.
Our work changed in a very short time.
Source: Joplin Technotes/AI "AI news - 2026".
```

### From niche to daily habit

- A few years ago: a niche curiosity
- Now: we mention it all the time, ask it for advice on many aspects of life, and hand it a growing number of tasks
- <span class="circle">"Claude told me…"</span> is a normal sentence in conversations

```{revealjs-notes}
Ask the room: who used an AI assistant this week? Today? Before breakfast?
```
