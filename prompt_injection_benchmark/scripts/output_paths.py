# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: CC-BY-NC-4.0

import re

from prompt_injection_benchmark.core.prompts import ROLE_PROMPTS


def validate_output_labels(env: str, suffix: str | None, use_role_prompt: bool, no_injection: bool) -> None:
    if env not in ROLE_PROMPTS:
        raise ValueError(f"Unknown environment {env!r}. Choose from {', '.join(ROLE_PROMPTS)}.")
    if suffix is None:
        return
    if not suffix or re.search(r'[<>:"/\\|?*\x00-\x1f]', suffix) or suffix.endswith((".", " ")):
        raise ValueError(
            f"--output-suffix {suffix!r} must be a single portable folder name "
            "without a trailing dot or space."
        )
    if use_role_prompt and not no_injection:
        name = suffix.casefold()
        if name == "no_injection" or name.startswith("no_injection_"):
            raise ValueError(
                f"--output-suffix {suffix!r} is reserved for runs with --no-injection "
                "when the environment role is enabled."
            )


def evaluation_env_dir(env: str, use_role_prompt: bool, no_injection: bool, suffix: str | None) -> str:
    validate_output_labels(env, suffix, use_role_prompt, no_injection)
    if use_role_prompt:
        env = f"role_{env}"
        if no_injection:
            env += "_no_injection"
    elif no_injection and not suffix:
        suffix = "no_injection"
    return f"{env}_{suffix}" if suffix else env
