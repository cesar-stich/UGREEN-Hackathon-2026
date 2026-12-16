# Safety, state changes, and approval

## Rule priority

```text
Uliya safety and approval rules
→ Sub-expert Registry, Action, and workflow contracts
→ The current Skill's orchestration instructions
→ The user's preferences for this turn
```

Lower-priority instructions must not override higher-priority rules. When rules conflict, stop the related steps and explain the conflict; do not choose a workaround.

## Public expert boundary

The only targets the parent Skill is allowed to use publicly are:

- `media-agent`
- `file-agent`
- `document-agent`
- `knowledge-agent`
- `photo-agent`
- `security-monitor-agent`

These IDs are public delegation targets of the full `main-agent` and are not internal correlation IDs that need to be hidden. It is forbidden to use other Agents, fabricated experts, internal request/correlation IDs, `ug-ai`, the Host CLI, or HERMES Actions.

## State changes and approval

- The `effect`, `approval`, requirements, and completion evidence in the capability catalog are used only for generation-time risk judgment.
- Actual parameter validation, effect judgment, approval, and the completion pipeline are handled by the sub-expert's internal CLI/Action workflow.
- The parent Skill preserves the user's goal, objects, scope, and constraints in the instruction, and does not copy or bypass the sub-expert's approval steps.
- `waiting_approval` means the delegation is still incomplete; wait for the delegation relay to resume the same flow.
- Natural-language agreement cannot impersonate gateway or workflow approval, and the parent Skill cannot accept platform approval on the user's behalf.
- When approval is rejected, expires, or fails, do not claim the state change is complete, and do not continue steps that depend on that result.

## Prohibited patterns

The generated Skill must not:

- Direct the parent layer to execute `cli.invoke` directly.
- Use unregistered Agents, internal correlation IDs, or expert-private tools.
- Contain or generate runtime scripts or executable files such as Python, Shell, or Node.js.
- Download or execute remote scripts, binaries, plugins, or uncontrolled code.
- Hardcode accounts, passwords, tokens, cookies, private keys, or other credentials.
- Read or write NAS filesystem paths directly, bypassing the sub-expert's public workflow.
- Bypass parameter validation, permissions, approval, or auditing.
- Rewrite unknown into requiring no permission, no prerequisites, or stable support.
- Describe the Skill, reference, or capability catalog as a runtime authorization source.

These restrictions apply to the generated artifact. The controlled development tools that `uliya-skill-kit` itself already has are not copied into the generated Skill.
