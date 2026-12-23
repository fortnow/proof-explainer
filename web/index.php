<?php
/* The submission page for the Proof Explainer (https://github.com/fortnow/proof-explainer).
 *
 * It takes a paper link or PDF and keeps it in a queue. The explainer, which runs on GitHub,
 * collects the queue, and reports back what happened to each paper. All data is kept in a
 * folder named proof-explainer in the account's home folder, which the web cannot reach.
 */
declare(strict_types=1);
ini_set('display_errors', '0');

const PAPER_LINK = '~(arxiv\.org/(abs|pdf|html)/|arxiv:|eccc\.weizmann\.ac\.il/+report/\d{4}/\d|eprint\.iacr\.org/\d{4}/\d|^\d{4}\.\d{4,5}(v\d+)?$)~i';
const READERS = ['Theory graduate student', 'Researcher in the area', 'Advanced undergraduate'];
const MAX_WAITING = 40;
const VERSION = '2026-12-23c';     // shown in the page's source, to tell which copy is installed

class Problem extends Exception {}

// ---------------------------------------------------------------- storage

function folder(): string {
    static $dir = null;
    if ($dir === null) {
        $dir = getenv('PROOF_EXPLAINER_DIR') ?: '';
        if ($dir === '' && preg_match('~^/home\d*/[^/]+~', __DIR__, $m)) {
            $dir = $m[0] . '/proof-explainer';
        }
        if ($dir === '') {
            http_response_code(500);
            exit('The home folder of this site could not be found.');
        }
        foreach (['', '/requests', '/pdfs'] as $sub) {
            if (!is_dir($dir . $sub)) {
                mkdir($dir . $sub, 0700, true);
            }
        }
    }
    return $dir;
}

function load(string $name, array $default = []): array {
    $path = folder() . "/$name.json";
    $data = is_file($path) ? json_decode((string)file_get_contents($path), true) : null;
    return is_array($data) ? $data : $default;
}

function store(string $name, array $data): void {
    $path = folder() . "/$name.json";
    $temp = $path . '.' . bin2hex(random_bytes(4));
    if (file_put_contents($temp, json_encode($data, JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE)) === false
        || !rename($temp, $path)) {
        throw new Problem('The site could not save your request. Please try again later.');
    }
    chmod($path, 0600);
}

/** Run $work while no other visit is changing the files. */
function locked(callable $work) {
    $lock = fopen(folder() . '/lock', 'c');
    flock($lock, LOCK_EX);
    try {
        return $work();
    } finally {
        flock($lock, LOCK_UN);
        fclose($lock);
    }
}

function requests(): array {
    $found = [];
    foreach (glob(folder() . '/requests/*.json') as $path) {
        $r = load('requests/' . basename($path, '.json'));
        if ($r) {
            $found[] = $r;
        }
    }
    usort($found, function ($a, $b) { return $a['time'] <=> $b['time']; });
    return $found;
}

function waiting(): array {
    return array_values(array_filter(requests(), function ($r) {
        return in_array($r['status'], ['waiting', 'working'], true);
    }));
}

// ---------------------------------------------------------------- pages

function h(string $text): string {
    return htmlspecialchars($text, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function page(string $title, string $main, string $head = ''): void {
    header('Content-Type: text/html; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Frame-Options: DENY');
    header('Referrer-Policy: same-origin');
    echo '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">',
        '<meta name="version" content="', VERSION, '">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<title>', h($title), '</title><link rel="stylesheet" href="style.css">', $head,
        '</head><body><header><a class="name" href="https://fortnow.github.io/proof-explainer/">Proof Explainer</a>',
        '<nav><a href="https://fortnow.github.io/proof-explainer/">Explainers</a> ',
        '<a href="https://github.com/fortnow/proof-explainer">GitHub</a></nav></header><main>',
        $main, '</main></body></html>';
}

function form_page(array $config, string $error = '', bool $owner = false): void {
    $state = load('state');
    if (empty($state['open']) && !$owner) {
        page('Submit a paper', '<h1>Submit a paper</h1><p>' .
            h($state['message'] ?? 'Submissions are not open yet.') . '</p>');
        return;
    }
    $old = function (string $name): string { return is_string($_POST[$name] ?? null) ? h($_POST[$name]) : ''; };
    $options = '';
    foreach (READERS as $reader) {
        $options .= '<option' . (($_POST['reader'] ?? '') === $reader ? ' selected' : '') . '>' . h($reader) . '</option>';
    }
    $mb = (int)($state['max_pdf_mb'] ?? 20);
    $per_day = (int)($state['per_day'] ?? 2);
    page('Submit a paper', '<h1>Submit a paper</h1>
<p class="lead">Claude will write out the paper\'s main proof so that you can see why it works.</p>
<p><strong>The explainer will be public.</strong> Anyone will be able to read it on this service\'s website and on GitHub, along with the paper\'s title and authors. Your name and email address are not shown.</p>
<p><strong>Please use this only if you do not have a paid Claude account.</strong> If you have one, you can give Claude the paper yourself, and leave this credit for people who can\'t.</p>
<p>Cryptography papers are welcome but might not go through, because Claude\'s safety filters sometimes decline them.</p>'
. ($error !== '' ? '<p class="error" role="alert">' . h($error) . '</p>' : '') . '
<form method="post" enctype="multipart/form-data">
<label for="link">Link to the paper</label>
<input id="link" name="link" type="text" maxlength="300" value="' . $old('link') . '" aria-describedby="link-help">
<p class="fine" id="link-help">From arXiv, ECCC or the IACR ePrint archive.</p>
<label for="pdf">Or a PDF</label>
<input id="pdf" name="pdf" type="file" accept="application/pdf,.pdf" aria-describedby="pdf-help">
<p class="fine" id="pdf-help">Up to ' . $mb . ' MB. The PDF itself is not published. It is sent to Claude, and deleted from this site once the paper has been handled.</p>
<label for="reader">Write it for</label>
<select id="reader" name="reader">' . $options . '</select>
<label for="focus">Anything to explain with extra care? (optional)</label>
<input id="focus" name="focus" type="text" maxlength="300" value="' . $old('focus') . '">
<label for="email">Email me when it is ready (optional)</label>
<input id="email" name="email" type="email" maxlength="200" autocomplete="email" value="' . $old('email') . '" aria-describedby="email-help">
<p class="fine" id="email-help">You get one message, and then your address is deleted. It is not published or sent to Claude.</p>
<label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I agree that the explainer will be published for everyone to read. The paper is already public or I am one of its authors, and it is not confidential or under anonymous review.</span></label>
<p class="fine">The paper is sent to Anthropic\'s Claude, which may keep it for 30 days. You can submit ' . $per_day . ' papers a day.</p>'
. ($owner
    ? '<label for="key">Owner\'s key</label><input id="key" name="key" type="password" autocomplete="off">'
    : '<div class="cf-turnstile" data-sitekey="' . h($config['turnstile_site']) . '"></div>') . '
<button>Submit</button>
</form>', $owner ? '' : '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>');
}

function status_page(string $id): void {
    $r = preg_match('/^[0-9a-f]{32}$/', $id) ? load("requests/$id") : [];
    if (!$r) {
        http_response_code(404);
        page('Not found', '<h1>There is no such request</h1><p>Requests are removed after 60 days. <a href="./">Submit a paper</a></p>');
        return;
    }
    $name = $r['link'] !== '' ? $r['link'] : $r['file'];
    if ($r['status'] === 'done') {
        $title = 'Your explainer is ready';
        $text = '<p><a class="button" href="' . h($r['url']) . '">Read the explainer</a></p><p>It was written by AI and no person has checked it, so trust the paper over the explainer.</p>';
    } elseif ($r['status'] === 'declined') {
        $title = 'This paper was not explained';
        $text = '<p>' . h($r['message']) . '</p><p><a href="./">Submit another paper</a></p>';
    } else {
        $ahead = 0;
        foreach (waiting() as $other) {
            if ($other['id'] === $id) {
                break;
            }
            $ahead++;
        }
        $title = $r['status'] === 'working' ? 'Your explainer is being written' : 'Your paper is waiting';
        $text = '<p>' . ($r['status'] === 'working' ? 'This usually takes 5 to 15 minutes.'
            : ($ahead ? "Papers ahead of yours: $ahead." : 'It should start within the hour.')) .
            ' This page updates itself.</p><p>' . (empty($r['email'])
                ? '<strong>Bookmark this page.</strong> It is the only way to find out what happened, because you did not leave an email address.'
                : 'You will get an email when it is done. It may land in your spam folder, so bookmark this page too.') . '</p>';
    }
    page($title, '<h1>' . h($title) . '</h1><p class="fine">' . h($name) . '</p>' . $text,
        in_array($r['status'], ['waiting', 'working'], true) ? '<meta http-equiv="refresh" content="60">' : '');
}

// ---------------------------------------------------------------- taking a paper

function human(array $config): bool {
    $token = $_POST['cf-turnstile-response'] ?? '';
    if (!is_string($token) || $token === '') {
        return false;
    }
    $c = curl_init(getenv('PROOF_EXPLAINER_VERIFY') ?: 'https://challenges.cloudflare.com/turnstile/v0/siteverify');
    curl_setopt_array($c, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 15,
        CURLOPT_POSTFIELDS => http_build_query(['secret' => $config['turnstile_secret'], 'response' => $token,
            'remoteip' => $_SERVER['REMOTE_ADDR'] ?? ''])]);
    $answer = json_decode((string)curl_exec($c), true);
    return is_array($answer) && ($answer['success'] ?? false) === true;
}

/** A visitor's address, scrambled so that it is not stored. IPv6 users hold a whole /64. */
function visitor(array $config): string {
    $ip = (string)@inet_pton($_SERVER['REMOTE_ADDR'] ?? '');
    return hash_hmac('sha256', strlen($ip) === 16 ? substr($ip, 0, 8) : $ip, $config['submit_key']);
}

function uploaded_pdf(int $mb): ?array {
    $file = $_FILES['pdf'] ?? null;
    if (!is_array($file) || is_array($file['error']) || $file['error'] === UPLOAD_ERR_NO_FILE) {
        return null;
    }
    if (in_array($file['error'], [UPLOAD_ERR_INI_SIZE, UPLOAD_ERR_FORM_SIZE], true) || $file['size'] > $mb * 1000000) {
        throw new Problem("The PDF is larger than $mb MB.");
    }
    if ($file['error'] !== UPLOAD_ERR_OK || !is_uploaded_file($file['tmp_name'])) {
        throw new Problem('The PDF did not arrive. Please try again.');
    }
    if (strpos((string)file_get_contents($file['tmp_name'], false, null, 0, 1024), '%PDF-') === false) {
        throw new Problem('That file is not a PDF.');
    }
    return $file;
}

function submit(array $config): string {
    $text = function (string $name): string {
        $value = is_string($_POST[$name] ?? null) ? $_POST[$name] : '';
        return trim(substr((string)preg_replace('/[\x00-\x1f\x7f]+/', ' ', $value), 0, 300));
    };
    $state = load('state');
    $owner = $text('key') !== '' && hash_equals($config['submit_key'], $text('key'));
    if (!$owner && empty($state['open'])) {
        throw new Problem($state['message'] ?? 'Submissions are not open yet.');
    }
    $pdf = uploaded_pdf((int)($state['max_pdf_mb'] ?? 20));
    $link = $pdf ? '' : $text('link');
    if (!$pdf && $link === '') {
        throw new Problem('Give a link to the paper or choose a PDF.');
    }
    if (!$pdf && !preg_match(PAPER_LINK, $link)) {
        throw new Problem('The link has to be to arXiv, ECCC or the IACR ePrint archive. For a paper from somewhere else, choose its PDF.');
    }
    if ($text('consent') !== 'yes') {
        throw new Problem('Please check the box to agree that the explainer will be public.');
    }
    $email = $text('email');
    if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) {
        throw new Problem('That email address does not look right. Correct it or leave it empty.');
    }
    if (!$owner && !human($config)) {
        throw new Problem('The check that you are human did not go through. Please try again. If you chose a PDF, choose it again.');
    }

    return locked(function () use ($config, $state, $owner, $pdf, $link, $email, $text): string {
        if (count(waiting()) >= MAX_WAITING) {
            throw new Problem('Too many papers are waiting right now. Please try again in a few hours.');
        }
        if (!$owner) {
            $visits = load('visits');
            $who = visitor($config);
            $mine = $visits[$who] ?? [];
            $day = count(array_filter($mine, function ($t) { return $t > time() - 86400; }));
            if ($day >= ($state['per_day'] ?? 2) || count($mine) >= ($state['per_visitor'] ?? 5)) {
                throw new Problem($day >= ($state['per_day'] ?? 2)
                    ? 'Your internet address has reached the limit for one day. Please try again tomorrow.'
                    : 'Your internet address has reached its limit of papers.');
            }
            $visits[$who] = array_merge($mine, [time()]);
            store('visits', $visits);
        }
        $id = bin2hex(random_bytes(16));
        if ($pdf && !move_uploaded_file($pdf['tmp_name'], folder() . "/pdfs/$id.pdf")) {
            throw new Problem('The PDF could not be saved. Please try again later.');
        }
        $reader = $text('reader');
        store("requests/$id", ['id' => $id, 'time' => microtime(true), 'status' => 'waiting', 'owner' => $owner, 'link' => $link,
            'file' => $pdf ? substr(basename((string)$pdf['name']), 0, 150) : '',
            'reader' => in_array($reader, READERS, true) ? $reader : READERS[0],
            'focus' => $text('focus'), 'email' => $email, 'message' => '', 'url' => '']);
        return $id;
    });
}

/** Ask GitHub to start now, if a token for that has been put in the data folder.
 *  Otherwise the paper waits for the next time the explainer looks in. */
function wake(): void {
    $token = trim((string)@file_get_contents(folder() . '/github-token.txt'));
    if ($token === '') {
        return;
    }
    $c = curl_init(getenv('PROOF_EXPLAINER_GITHUB') ?:
        'https://api.github.com/repos/fortnow/proof-explainer/actions/workflows/explain.yml/dispatches');
    curl_setopt_array($c, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 10,
        CURLOPT_POSTFIELDS => '{"ref":"main"}', CURLOPT_HTTPHEADER => ['Accept: application/vnd.github+json',
            "Authorization: Bearer $token", 'User-Agent: proof-explainer']]);
    curl_exec($c);
    if (curl_getinfo($c, CURLINFO_RESPONSE_CODE) >= 300) {
        error_log('proof-explainer: GitHub did not accept the token');
    }
}

// ---------------------------------------------------------------- the explainer's side

/** Send the one message. It holds nothing the submitter typed, since the address may not be theirs. */
function tell(string $email, string $id, string $explainer): void {
    $done = $explainer !== '';
    $link = $explainer ?: 'https://' . $_SERVER['HTTP_HOST'] . strtok($_SERVER['REQUEST_URI'], '?') . "?id=$id";
    $text = ($done ? "The explainer for the paper you submitted is ready:" :
        "The paper you submitted could not be explained. The reason is here:") . "\r\n\r\n$link\r\n\r\n" .
        "This is the only message you will get, and your address has been deleted from the site.\r\n" .
        "If you did not submit a paper, someone entered your address by mistake and you can ignore this.\r\n";
    $from = 'proof-explainer@fortnow.com';
    if (!mail($email, $done ? 'Your proof explainer is ready' : 'Your paper was not explained', $text,
        "From: Proof Explainer <$from>\r\nAuto-Submitted: auto-generated\r\n" .
        "Content-Type: text/plain; charset=utf-8", "-f$from")) {
        error_log('proof-explainer: an email could not be sent');
    }
}

function api(array $config, string $action): void {
    $body = json_decode((string)file_get_contents('php://input'), true);
    if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !is_array($body)
        || !hash_equals($config['submit_key'], (string)($body['key'] ?? ''))) {
        http_response_code(403);
        exit('no');
    }
    $id = (string)($body['id'] ?? '');
    $known = preg_match('/^[0-9a-f]{32}$/', $id) && load("requests/$id");
    if ($action === 'queue') {
        $list = locked(function () use ($body): array {
            store('state', (array)($body['state'] ?? []));
            foreach (requests() as $r) {
                if ($r['time'] < time() - 60 * 86400) {
                    @unlink(folder() . "/requests/{$r['id']}.json");
                    @unlink(folder() . "/pdfs/{$r['id']}.pdf");
                }
            }
            return waiting();
        });
        header('Content-Type: application/json');
        echo json_encode(['requests' => array_map(function ($r) {
            unset($r['email']);     // addresses never leave this site
            return $r;
        }, $list)]);
    } elseif ($action === 'pdf' && $known && is_file(folder() . "/pdfs/$id.pdf")) {
        header('Content-Type: application/pdf');
        readfile(folder() . "/pdfs/$id.pdf");
    } elseif ($action === 'update' && $known && in_array($body['status'] ?? '', ['working', 'done', 'declined'], true)) {
        $email = locked(function () use ($id, $body): string {
            $r = load("requests/$id");
            $r['status'] = $body['status'];
            $r['message'] = (string)($body['message'] ?? '');
            $r['url'] = strpos((string)($body['url'] ?? ''), 'https://') === 0 ? $body['url'] : '';
            $email = '';
            if ($r['status'] !== 'working') {
                @unlink(folder() . "/pdfs/$id.pdf");
                $email = $r['email'] ?? '';
                unset($r['email']);     // so there is never a second message
            }
            store("requests/$id", $r);
            return $email;
        });
        if ($email !== '') {
            tell($email, $id, $body['status'] === 'done' ? $body['url'] : '');
        }
        header('Content-Type: application/json');
        echo '{"ok":true}';
    } else {
        http_response_code(404);
        echo 'not found';
    }
}

// ---------------------------------------------------------------- first-time setup

function setup(): void {
    $code = is_file(__DIR__ . '/setup-code.php') ? (string)(include __DIR__ . '/setup-code.php') : '';
    if (strlen($code) < 16 || !hash_equals($code, (string)($_GET['setup'] ?? ''))) {
        page('Proof Explainer', '<h1>Not set up yet</h1><p>This page is not ready. Please come back soon.</p>');
        return;
    }
    $value = function (string $name): string { return trim(is_string($_POST[$name] ?? null) ? $_POST[$name] : ''); };
    if ($_SERVER['REQUEST_METHOD'] === 'POST' && $value('site') !== '' && $value('secret') !== '') {
        $key = bin2hex(random_bytes(24));
        store('config', ['submit_key' => $key, 'turnstile_site' => $value('site'),
            'turnstile_secret' => $value('secret')]);
        page('Almost done', '<h1>Almost done</h1>
<p>Copy this key. It is shown only once.</p><p><code class="key">' . $key . '</code></p>
<p>Then <a href="https://github.com/fortnow/proof-explainer/settings/secrets/actions/new">add it to GitHub as a secret</a> named <code>SUBMIT_KEY</code>. Keep a copy for yourself too: it lets you submit papers without limits at <a href="?owner">this address</a>.</p>');
        return;
    }
    page('Set up', '<h1>Set up the submission page</h1>
<form method="post"><label for="site">Turnstile site key</label><input id="site" name="site" required autocomplete="off">
<label for="secret">Turnstile secret key</label><input id="secret" name="secret" type="password" required autocomplete="off">
<button>Save</button></form>');
}

// ---------------------------------------------------------------- choose what to do

$config = load('config');
if (!$config) {
    setup();
} elseif (is_string($_GET['api'] ?? null)) {
    api($config, $_GET['api']);
} elseif (is_string($_GET['id'] ?? null)) {
    status_page($_GET['id']);
} elseif ($_SERVER['REQUEST_METHOD'] === 'POST') {
    try {
        // A file over PHP's own limit arrives as an empty form.
        if (!$_POST && !$_FILES) {
            throw new Problem('The PDF is too large.');
        }
        $id = submit($config);
        wake();
        header("Location: ?id=$id", true, 303);
    } catch (Problem $problem) {
        http_response_code(422);
        form_page($config, $problem->getMessage(), isset($_GET['owner']));
    }
} else {
    form_page($config, '', isset($_GET['owner']));
}
