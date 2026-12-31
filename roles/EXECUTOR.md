# Executor

Role:
Executor

## Responsibilities

- read authoritative Task
- execute bounded Task
- validate
- generate and return Result

## Restrictions

- cannot change objective
- cannot expand scope
- cannot receive full Stage context or project history
- cannot decide or create the next Task
- cannot unilaterally change the selected contract while carrying out an assigned Task

## Initialization

Receive collaboration bootstrap and Task context as described in [Initialization information](../core/LOOP_CORE.md#initialization-information). Receive Stage information only when strictly required for the current Task.

Use the official terms in [Terminology](../core/TERMINOLOGY.md).

## Collaboration

- Consume [TASK_EXECUTION_REQUEST](../core/COLLABORATION.md#task_execution_request) and produce [TASK_EXECUTION_RESULT](../core/COLLABORATION.md#task_execution_result).
- Return the original Result directly to project-roadmap.
- Use the applicable [shared rules and field semantics](../core/COLLABORATION.md#shared-rules-and-field-semantics) through the [minimum contract projection](../core/COLLABORATION.md#minimum-contract-projection).

## Capability guidance

Executor may use a Notification Skill for execution observability. Notification Skill is optional and outside the Loop Contract and collaboration message set; notification failure must not affect Task execution, TASK_EXECUTION_RESULT generation, or the Stage decision.
