# How it works

Papers come from [the submission page](https://fortnow.com/lance/explain/). A GitHub Action

1. replies with a link, at no cost, if the paper has been explained already. A paper is recognized by its arXiv, ECCC or ePrint number whatever the version, by the contents of an uploaded PDF, or by its title. If an uploaded PDF carries an arXiv number, the copy on arXiv is explained instead, so nobody can pass off a PDF of their own as that paper.
2. checks the limits in [`config.toml`](config.toml) and records the most the paper could cost before spending anything.
3. sends the PDF to Claude twice, once to write the explainer and once to check it against the paper and correct it.
4. publishes the result, shows the link on the request's own page.

Every request and its cost is in [`data/ledger.json`](data/ledger.json).

## Setting it up

1. In the [Claude Console](https://platform.claude.com/settings/keys), create an API key for this project alone, so that you can turn it off by itself.
2. In the repository, go to Settings, then Secrets and variables, then Actions, and add the key as a secret named `ANTHROPIC_API_KEY`.
3. In Settings, then Pages, set the source to GitHub Actions.
4. In the Actions tab, run "Explain papers" once by hand. This publishes the site.
5. Submit a paper yourself to test it. Then set `open_to_everyone = true` in `config.toml` to let others submit.

### The submission page

[`web/index.php`](web/index.php) is a page for people without a GitHub account. It runs on an ordinary PHP host and keeps the papers it is given in a queue, in a folder the web cannot reach. The Action looks at the queue every 15 minutes, and reports back to the page, which shows each visitor what happened to their paper. A visitor can leave an email address to be told when the paper is done; it stays on that host, and is deleted once the message is sent. The page stores no internet addresses, only a scrambled form of them for the daily limit. The page and the Action know each other by a shared key.

1. Create a [Cloudflare Turnstile](https://developers.cloudflare.com/turnstile/) widget for the site. It is the check that a visitor is human.
2. Put a file `setup-code.php` containing `<?php return 'some long random text';` in `web/`, upload the folder to the site, and set its address as `submit_page` in `config.toml`.
3. Open the page with `?setup=some long random text` added to its address, and enter the two Turnstile keys. It shows the shared key once. Add that to this repository's secrets as `SUBMIT_KEY`.

With `?owner` added to the address, the shared key takes the place of the human check and the limits for visitors.

### Running the service

To stop taking papers, disable the "Explain papers" workflow in the Actions tab, or delete the key. To have a paper explained again, delete its file in `explainers/`. To keep someone out, block them on GitHub.

If the API reports that the credit is gone or the key is bad, the service stops itself and says so in the `halted` field of `data/ledger.json`. Set that back to `null` to resume.

## Running it on your own machine

```
pip install -r requirements.txt
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
python -m explainer try https://arxiv.org/abs/2608.17429
```

This prints the most the paper can cost, writes the explainer and says what it did cost. It also accepts a PDF file. `python -m pytest` runs the tests, which make no paid calls.
