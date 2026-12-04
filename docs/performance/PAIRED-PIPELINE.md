# MM-0.2.2-2.3 — paired offline draft experiment

The current offline Book/Resource/Quiz draft path is measured twice with
the pinned original and optimized GIFT parser, respectively. All other
pipeline code and inputs stay fixed. Three warmups and thirty paired
alternating measurements per size (10/100/250 questions). Exported JSON
and Moodle XML hashes must be identical. First calls and warmed samples
are recorded, but filesystem cold cache is uncontrolled. RSS is not
compared in this shared-process test. No production bindings are changed
outside the experiment, no Moodle remote calls, no native activation.
