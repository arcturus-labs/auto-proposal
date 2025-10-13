# Decision: Adopt Proposal Schema v2 for Consulting Documents

## Context
The agentics project currently uses schemas to structure consulting proposal documents. There are two versions of the proposal schema available:
- `schemas/proposal-v1.schema.json` (legacy)
- `schemas/proposal-v2.schema.json` (current)

The v2 schema provides a more comprehensive and structured approach to consulting document creation with enhanced fields for methodology options, joint accountabilities, and terms and conditions. As the project evolves and consulting practices become more sophisticated, we need to standardize on the more robust schema version.

The v2 schema introduces several improvements:
- Enhanced methodology section with support for multiple consulting package options
- Structured joint accountabilities section separating client and consultant responsibilities
- Comprehensive terms and conditions with pricing and payment terms
- Better alignment with professional consulting document standards

## Alternatives Considered
- **Continue using v1 schema**: Simpler structure but lacks comprehensive fields needed for professional consulting proposals
- **Maintain both schemas**: Creates inconsistency and confusion about which schema to use
- **Create a v3 schema**: Unnecessary complexity when v2 already meets current requirements
- **Use unstructured documents**: Lacks consistency and makes automation difficult

## Decision
Adopt `schemas/proposal-v2.schema.json` as the standard schema for all consulting proposal documents in the agentics project. All new proposals should use the v2 schema, and existing v1 proposals should be migrated when updated.

Key aspects of this decision:
- Use v2 schema for all new consulting proposals
- Phase out v1 schema usage over time
- Update tooling and automation to reference v2 schema
- Ensure all team members are trained on the v2 schema structure
- Document the v2 schema fields and their intended usage

## Consequences
**Positive:**
- **Comprehensive proposals**: v2 schema captures all necessary elements for professional consulting documents
- **Standardization**: Single schema reduces confusion and ensures consistency
- **Better client communication**: Structured format improves proposal clarity and professionalism
- **Enhanced automation**: Rich schema enables better tooling and document generation
- **Scalability**: v2 schema supports complex consulting engagements with multiple options

**Negative:**
- **Migration effort**: Existing v1 proposals may need to be updated
- **Learning curve**: Team needs to adapt to more comprehensive schema structure
- **Complexity**: v2 schema has more fields which may be overkill for simple engagements
- **Maintenance overhead**: More complex schema requires more careful validation

## Date
2025-09-16