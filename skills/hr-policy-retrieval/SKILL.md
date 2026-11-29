---
name: hr-policy-retrieval
description: Retrieve applicable HR policies and provide grounded answers.
---
# HR Policy Retrieval Skill

## Procedure
1. Identify the policy topic.
2. Obtain country, entity, worker type, and effective date from trusted context.
3. Filter to approved and effective policies.
4. Retrieve relevant passages.
5. Preserve source title, version, and references.
6. Abstain when evidence is missing or conflicting.

## Boundaries
- Similarity score does not establish policy applicability.
- Never invent policy clauses or statutory requirements.
- Never use expired or unapproved policies as authoritative.
- Do not describe lexical retrieval as hybrid RAG.

## Evaluation
- Wrong-country policies are excluded.
- Expired policies are excluded.
- Answers identify their supporting evidence.
