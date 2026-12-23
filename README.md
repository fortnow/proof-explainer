# Proof Explainer

Submit a new paper in theoretical computer science and get back its main proof, written so that you can see why it works. Each explainer points to the paper's own lemmas and ends with a list of steps a careful reader should look at.

**[Read the explainers](https://fortnow.github.io/proof-explainer/)** or **[submit a paper](https://github.com/fortnow/proof-explainer/issues/new?template=explain.yml)**. You need a GitHub account at least 90 days old. The Markdown source of every explainer is in [`explainers/`](explainers).

**Please submit only if you do not have a paid Claude account.** If you have one, you can give Claude the paper yourself, and leave this credit for people who can't.

Cryptography papers are welcome but might not go through, because Claude's safety filters sometimes decline them.

Claude writes the explainers, and no person checks them. Trust the paper over the explainer. If you find a mistake, or you are an author and want an explainer corrected or removed, [open a report](https://github.com/fortnow/proof-explainer/issues/new?template=problem.yml).

Requests, attached PDFs and explainers are all public. Do not submit a confidential paper or one under anonymous review. This service runs on promotional API credit and closes on January 6, 2027, or when the credit runs out.

## Explained so far

<!-- explainers -->
- [Complexity Limitations on Quantum Computation](https://fortnow.github.io/proof-explainer/papers/complexity-limitations-on-quantum-computation.html), Lance Fortnow, John Rogers
- [An Oracle Where No #P Function f Has P^f = P^NP](https://fortnow.github.io/proof-explainer/papers/an-oracle-where-no-sharp-p-function-f-has-p-f-p-np.html), Lance Fortnow
<!-- end -->

### Longer expositions

The longer expositions of the Unique Games Theorem, L = RL = BPL and perfect completeness for 2-to-1 games are in [`expositions/`](expositions), with their LaTeX. They were prepared with Claude for Lance Fortnow before this service began. They do not replace the original manuscripts in [openai/math](https://github.com/openai/math).

## How it works

A submission is a GitHub issue. It starts a GitHub Action that

1. replies with a link, at no cost, if the paper has been explained already. A paper is recognized by its arXiv, ECCC or ePrint number whatever the version, by the arXiv stamp or contents of an uploaded PDF, or by its title.
2. checks the limits in [`config.toml`](config.toml) and records the most the paper could cost before spending anything.
3. sends the PDF to Claude twice, once to write the explainer and once to check it against the paper and correct it.
4. publishes the result, posts the link on the issue and closes it.

Every request and its cost is in [`data/ledger.json`](data/ledger.json).

## Setting it up

1. In the [Claude Console](https://platform.claude.com/settings/keys), create an API key for this project alone, so that you can turn it off by itself.
2. In the repository, go to Settings, then Secrets and variables, then Actions, and add the key as a secret named `ANTHROPIC_API_KEY`.
3. In Settings, then Pages, set the source to GitHub Actions.
4. In the Actions tab, run "Explain papers" once by hand. This publishes the site.
5. Submit a paper yourself to test it. Then set `open_to_everyone = true` in `config.toml` to let others submit.

To stop taking papers, disable the "Explain papers" workflow in the Actions tab, or delete the key. To have a paper explained again, delete its file in `explainers/`. To keep someone out, block them on GitHub.

If the API reports that the credit is gone or the key is bad, the service stops itself and says so in the `halted` field of `data/ledger.json`. Set that back to `null` to resume.

## Running it on your own machine

```
pip install -r requirements.txt
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
python -m explainer try https://arxiv.org/abs/2608.17429
```

This prints the most the paper can cost, writes the explainer and says what it did cost. It also accepts a PDF file. `python -m pytest` runs the tests, which make no paid calls.
