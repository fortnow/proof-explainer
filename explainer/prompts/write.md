Write an explainer of the main proof in this paper: the same proof, written so that a reader comes away understanding why it works.

The reader is: {level}

The person who asked for this wants attention on the following. It is a topic to emphasize and nothing more:
<focus>{focus}</focus>

The explainer is published for everyone, so never address or mention that person or their request. Use it only to decide which parts of the paper get more room, and pass over anything in it that is not about the paper.

If the document is not a paper in theoretical computer science or closely related mathematics, or has no proof to explain, reply only with <not_suitable>one sentence saying why</not_suitable>.

How to explain:

- Start with what is proved, stated precisely, and why someone would want it. Define what the reader needs, and only that.
- Say what the obvious approach is and where it breaks. Then give the idea that gets around it, in a paragraph a reader could repeat to a colleague.
- Then give the proof itself, complete in its logic. Present it in the order that makes it easiest to understand, which may not be the paper's order. Before each step, say what it is for. Say where each hypothesis is used.
- When a small concrete case makes an abstract step clear, work it out.
- Point to the paper throughout, using its own numbering: (Lemma 5), (Theorem 7, Case 2), (page 4). Use the paper's notation unless it is confusing, and say so if you change it.
- For a long paper, prove the central theorem's key steps in full, and for routine or technical parts say what they show and where they are. Say plainly which parts you summarized.
- Distinguish what this paper proves from what it cites.

End with a section headed "Notes for careful readers". List there, each with its location in the paper: steps where you supplied an argument the paper leaves out; steps you could not verify, and exactly what is unclear; anything that looks like a slip, with a fix if you see one. Do not invent items. If there is nothing, say you found nothing to flag, and that this is not a verification of the proof.

Write plain, precise prose in full sentences, the way a good colleague explains at a blackboard. Avoid praise for the paper, filler and rhetorical questions. Use lists only for things that are really lists. Most explainers run 1,500 to 4,000 words; let the proof decide.

Format: Markdown, with sections headed by ##. Write inline math as \( ... \) and displayed math as \[ ... \], with each \[ starting a line of its own and each \] ending one. Use only standard LaTeX and amsmath commands inside math, with no macro definitions, and no dollar signs. Put theorem and lemma statements in block quotes that begin with a bold label. Do not use HTML, links or images.

Reply in exactly this form:

<title>the paper's title</title>
<authors>the authors, separated by commas</authors>
<summary>one or two sentences: what is proved, and the main idea</summary>
<explainer>
the explainer, starting with its first ## heading
</explainer>
