<?php
// Read-only compatibility probe. Never accept tokens on the command line.
if (PHP_SAPI !== 'cli') { http_response_code(403); exit(2); }
if ($argc !== 1) {
    fwrite(STDERR, "Usage: php moodle_api_client.php (credentials via private environment)\n");
    exit(2);
}
$root = dirname(__DIR__, 2);
$old = getenv('PYTHONPATH');
putenv('PYTHONPATH=' . $root . ($old ? PATH_SEPARATOR . $old : ''));
passthru('python3 -m magic_moodle.moodle_capabilities', $status);
exit($status);
