# Publication recovery (manifest v3)

The publisher records an operation intent before sending each potentially mutating request
when a state file is configured. A validated response and cleared intent are published
together in the manifest. A crash or error can leave an unresolved intent.
The next run stops before any remote mutation when such an intent is present.
Completed v1/v2 manifests can migrate; unfinished legacy manifests require review.
Older clients do not understand v3 and must not be used to bypass this check.

Recovery: preserve the original manifest and a current verified course backup; inspect
the remote course, section or activity identified by the intent, compare actual contents
and subordinate IDs with the intended plan, and retain evidence of the outcome.
Do not delete the manifest or replay the operation merely because a response was lost.
An automated reconciliation tool is not implemented by this change.

Limits: stateless publication of simple activities remains supported and has no journal.
The lock only covers cooperating local processes sharing a manifest.
On POSIX the journal writer fsyncs the containing directory after publishing the file.
Durability of newly created ancestor directories, Windows and remote filesystems is not
qualified by this change. A valid response is not an independent read-back of Moodle.
