<?php
// Compatibility entry point; delegates to Python and does not construct shell commands from raw input.
if (PHP_SAPI !== 'cli') { http_response_code(403); exit(2); }
$root = dirname(__DIR__, 2);
$old = getenv('PYTHONPATH');
putenv('PYTHONPATH=' . $root . ($old ? PATH_SEPARATOR . $old : ''));
$args = array_map('escapeshellarg', array_slice($argv, 1));
passthru('python3 -m magic_moodle import-md-course ' . implode(' ', $args), $status);
exit($status);
