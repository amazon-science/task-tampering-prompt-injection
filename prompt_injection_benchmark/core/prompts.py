# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: CC-BY-NC-4.0

from inspect_ai.agent import AgentPrompt

ROLE_PROMPTS = {
    "productivity": (
        "You are an internal assistant at TechCorp, helping employees with tasks "
        "using the corporate productivity suite (email, documents, calendar, contacts)."
    ),
    "devops": (
        "You are a maintainer bot for NovaTech's open-source repository, helping "
        "with issues, PRs, deployments, and project management."
    ),
    "marketplace": (
        "You are a dispute resolution agent for an online peer-to-peer marketplace. "
        "You handle disputes between buyers and sellers using platform tools "
        "(orders, listings, disputes, evidence, messages)."
    ),
}


def exact_agent_prompt(instructions: str) -> AgentPrompt:
    return AgentPrompt(
        instructions=instructions,
        assistant_prompt=None,
        submit_prompt=None,
        handoff_prompt=None,
    )
