<?php
// Compatibility entry point; no shell interpolation of untrusted parameters.
if (PHP_SAPI !== 'cli') { http_response_code(403); exit(2); }
$root = dirname(__DIR__, 2);
$old = getenv('PYTHONPATH');
putenv('PYTHONPATH=' . $root . ($old ? PATH_SEPARATOR . $old : ''));
$args = array_map('escapeshellarg', array_slice($argv, 1));
passthru('python3 -m magic_moodle.script_tools md-html ' . implode(' ', $args), $status);
exit($status);
