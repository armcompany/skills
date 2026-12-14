# Change classification

The executable classifier currently lives in cli/arm_experience.py and combines changed paths/extensions, added diff content, backend path signals and a conservative review-required fallback. Governance-file changes and uncertain non-backend changes require review. Keep the classifier fail-closed; add path/content fixtures when supporting a new stack. Extension alone is never the sole criterion.
