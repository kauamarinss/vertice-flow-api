# GERADO — não editar
# Gerado automaticamente por scripts/sync_contract.py a partir de contract/vertice-v1.openapi.json

from __future__ import annotations

from typing import Annotated, Any, Literal, Optional, Union

from pydantic import BaseModel, ConfigDict, Field, RootModel
from typing_extensions import TypeAliasType


class AdminAuditActionKind(
    RootModel[
        Literal[
            'org_created',
            'org_updated',
            'org_entitlements_updated',
            'org_suspended',
            'org_reactivated',
            'connector_availability_updated',
            'ticket_assumed',
            'ticket_resolved',
            'support_mode_started',
            'support_mode_ended',
        ]
    ]
):
    root: Literal[
        'org_created',
        'org_updated',
        'org_entitlements_updated',
        'org_suspended',
        'org_reactivated',
        'connector_availability_updated',
        'ticket_assumed',
        'ticket_resolved',
        'support_mode_started',
        'support_mode_ended',
    ]


class AdminAuditLogEntry(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    action_kind: AdminAuditActionKind
    actor: str
    at: str
    id: str
    summary: str
    target_label: str


class AgentMemoryConfig(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    context_sources: list[str]
    max_cost_per_run_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    max_tokens_per_run: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    persist_entity_context: bool
    require_human_approval_for_writes: bool
    short_term_window_messages: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]


class AgentPlaygroundSimulatedToolCall(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    permission_mode: str
    summary: str
    tool_label: str


class AgentRoleKind(RootModel[Literal['specialist', 'coordinator']]):
    root: Literal['specialist', 'coordinator']


class AgentShareScope(
    RootModel[Literal['organization', 'department_only', 'private_owner']]
):
    root: Literal['organization', 'department_only', 'private_owner']


class AgentStatus(RootModel[Literal['draft', 'shadow', 'active', 'archived']]):
    root: Literal['draft', 'shadow', 'active', 'archived']


class AgentTone(
    RootModel[
        Literal[
            'formal_audit', 'analytical_direct', 'consultative', 'operational_concise'
        ]
    ]
):
    root: Literal[
        'formal_audit', 'analytical_direct', 'consultative', 'operational_concise'
    ]


class AgentToolPermissionMode(
    RootModel[Literal['read_only', 'propose_with_approval', 'execute_governed']]
):
    root: Literal['read_only', 'propose_with_approval', 'execute_governed']


class AgentVersionSnapshot(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    created_at: str
    instructions: str
    model_id: str
    summary: str
    version: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class MonthlyBudgetCents(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class AiApiKeyScope(
    RootModel[Literal['organization', 'agent_override', 'workflow_override']]
):
    root: Literal['organization', 'agent_override', 'workflow_override']


class AiApiKeyStatus(RootModel[Literal['active', 'revoked', 'expired']]):
    root: Literal['active', 'revoked', 'expired']


class AiBillingMode(RootModel[Literal['byok', 'managed_quota']]):
    root: Literal['byok', 'managed_quota']


class AiFallbackChainEntry(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    model_id: str
    provider_id: str


class AiFallbackTrigger(
    RootModel[Literal['rate_limit_429', 'timeout', 'provider_5xx']]
):
    root: Literal['rate_limit_429', 'timeout', 'provider_5xx']


class AiKeyFormatValidationResult(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    checked_at: str
    format_valid: bool
    key_id: str
    message: str
    provider_id: str


class AiModelOption(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    context_window_tokens: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    id: str
    input_cost_per_1m_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    label: str
    output_cost_per_1m_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    supports_json_schema: bool
    supports_tools: bool


class LatencyP50Ms(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class AiProviderKind(
    RootModel[
        Literal[
            'openai',
            'anthropic',
            'google_gemini',
            'deepseek',
            'openrouter',
            'local_self_hosted',
        ]
    ]
):
    root: Literal[
        'openai',
        'anthropic',
        'google_gemini',
        'deepseek',
        'openrouter',
        'local_self_hosted',
    ]


class AiProviderStatus(
    RootModel[Literal['active', 'degraded', 'disabled', 'planned_local']]
):
    root: Literal['active', 'degraded', 'disabled', 'planned_local']


class AnonymousSession(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    authenticated: Literal[False]


class ApiErrorCode(
    RootModel[
        Literal[
            'UNAUTHORIZED',
            'INVALID_CREDENTIALS',
            'ACCOUNT_LOCKED',
            'MFA_INVALID_CODE',
            'MFA_CHALLENGE_EXPIRED',
            'SSO_DOMAIN_NOT_ALLOWED',
            'SSO_ASSERTION_INVALID',
            'SSO_USER_NOT_PROVISIONED',
            'FORBIDDEN',
            'CSRF_TOKEN_INVALID',
            'NOT_FOUND',
            'REVISION_CONFLICT',
            'DEPENDENCY_CONFLICT',
            'INVALID_STATE',
            'DUPLICATE_RESOURCE',
            'IDEMPOTENCY_KEY_REUSED',
            'VALIDATION_FAILED',
            'VALIDATION_ERROR',
            'RATE_LIMITED',
            'INTERNAL_ERROR',
            'SERVICE_UNAVAILABLE',
            'NETWORK_ERROR',
            'TIMEOUT_ERROR',
        ]
    ]
):
    root: Literal[
        'UNAUTHORIZED',
        'INVALID_CREDENTIALS',
        'ACCOUNT_LOCKED',
        'MFA_INVALID_CODE',
        'MFA_CHALLENGE_EXPIRED',
        'SSO_DOMAIN_NOT_ALLOWED',
        'SSO_ASSERTION_INVALID',
        'SSO_USER_NOT_PROVISIONED',
        'FORBIDDEN',
        'CSRF_TOKEN_INVALID',
        'NOT_FOUND',
        'REVISION_CONFLICT',
        'DEPENDENCY_CONFLICT',
        'INVALID_STATE',
        'DUPLICATE_RESOURCE',
        'IDEMPOTENCY_KEY_REUSED',
        'VALIDATION_FAILED',
        'VALIDATION_ERROR',
        'RATE_LIMITED',
        'INTERNAL_ERROR',
        'SERVICE_UNAVAILABLE',
        'NETWORK_ERROR',
        'TIMEOUT_ERROR',
    ]


class ApprovalStatus(
    RootModel[Literal['pending', 'approved', 'rejected', 'expired', 'cancelled']]
):
    root: Literal['pending', 'approved', 'rejected', 'expired', 'cancelled']


class BlockingDependency(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    id: str
    label: str
    type: str


class CapabilityRiskDeclaredBy(
    RootModel[Literal['vertice', 'provider', 'org_override']]
):
    root: Literal['vertice', 'provider', 'org_override']


class CapabilityRiskProfile(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    declared_by: CapabilityRiskDeclaredBy
    destructive: bool
    idempotent: bool
    provider_hints: dict[str, Any] | None = None
    reads_external: bool
    writes_external: bool


class CapabilitySource(
    RootModel[Literal['catalog', 'openapi', 'http_operation', 'mcp']]
):
    root: Literal['catalog', 'openapi', 'http_operation', 'mcp']


class CapacityRevisionRequestStatus(
    RootModel[Literal['requested', 'in_review', 'applied']]
):
    root: Literal['requested', 'in_review', 'applied']


class ConnectionEnvironment(RootModel[Literal['production', 'shadow', 'draft']]):
    root: Literal['production', 'shadow', 'draft']


class ConnectionStatus(
    RootModel[
        Literal[
            'pending_authorization',
            'active',
            'needs_reauth',
            'expired',
            'error',
            'rate_limited',
            'disabled',
        ]
    ]
):
    root: Literal[
        'pending_authorization',
        'active',
        'needs_reauth',
        'expired',
        'error',
        'rate_limited',
        'disabled',
    ]


class CertificateExpiresInDays(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class ConnectionTestResult(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    certificate_expires_in_days: CertificateExpiresInDays | None
    connection_id: str | None = None
    http_status: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    latency_ms: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    missing_scopes: list[str]
    ok: bool
    summary: str
    tested_at: str


class ConnectionUsageLog(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    agent_id: str | None = None
    calls_7d: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    capability_key: str
    connection_id: str
    id: str
    last_used_at: str
    source_kind: Literal['workflow', 'agent'] | None = None
    workflow_code: str
    workflow_id: str
    workflow_name: str


class ConnectorAuthType(
    RootModel[
        Literal['oauth2', 'api_key', 'basic', 'webhook_secret', 'custom_http', 'mcp']
    ]
):
    root: Literal['oauth2', 'api_key', 'basic', 'webhook_secret', 'custom_http', 'mcp']


class ConnectorAvailability(RootModel[Literal['available', 'beta_preview', 'planned']]):
    root: Literal['available', 'beta_preview', 'planned']


class ConnectorCapabilityFieldType(
    RootModel[Literal['string', 'number', 'boolean', 'object', 'array']]
):
    root: Literal['string', 'number', 'boolean', 'object', 'array']


class ConnectorCapabilityOutputField(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    example: str
    key: str
    label: str
    type: ConnectorCapabilityFieldType


class ConnectorCategory(
    RootModel[
        Literal[
            'google_workspace',
            'communication',
            'crm',
            'productivity',
            'support',
            'erp_business',
            'data',
            'marketing_ecommerce',
            'generic_api',
            'mcp_servers',
        ]
    ]
):
    root: Literal[
        'google_workspace',
        'communication',
        'crm',
        'productivity',
        'support',
        'erp_business',
        'data',
        'marketing_ecommerce',
        'generic_api',
        'mcp_servers',
    ]


class ConnectorConfigFieldType(
    RootModel[
        Literal[
            'text',
            'secret',
            'url',
            'select',
            'number',
            'boolean',
            'multiline',
            'json',
            'secret_ref',
            'certificate',
        ]
    ]
):
    root: Literal[
        'text',
        'secret',
        'url',
        'select',
        'number',
        'boolean',
        'multiline',
        'json',
        'secret_ref',
        'certificate',
    ]


class CustomHttpMethod(RootModel[Literal['GET', 'POST', 'PUT', 'PATCH', 'DELETE']]):
    root: Literal['GET', 'POST', 'PUT', 'PATCH', 'DELETE']


class CustomHttpOperationInputField(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    default_value: str | None = None
    description: str | None = None
    key: str
    label: str
    required: bool
    type: Literal['string', 'number', 'integer', 'boolean']


class DefaultApprovalCeilingCents(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class DeletionResult(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    deleted_at: str | None
    deletion_mode: Literal['hard', 'soft']
    id: str


class DepartmentColorHint(
    RootModel[Literal['neutral', 'terracotta', 'ai', 'amber', 'green']]
):
    root: Literal['neutral', 'terracotta', 'ai', 'amber', 'green']


class DepartmentEntity(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    color_hint: DepartmentColorHint
    id: str
    manager_member_id: str | None
    name: str
    organization_id: str
    slug: str


class DepartmentUsageBreakdown(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    ai_spend_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    department_name: str
    runs: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class EnabledPlatformModule(
    RootModel[
        Literal[
            'core_governance',
            'enterprise_security_sso',
            'freeze_windows_sod',
            'on_prem_gateway',
            'mcp_connectors',
        ]
    ]
):
    root: Literal[
        'core_governance',
        'enterprise_security_sso',
        'freeze_windows_sod',
        'on_prem_gateway',
        'mcp_connectors',
    ]


class EnvironmentVariableWorkflowRef(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    code: str
    id: str
    name: str


class AmountCents(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class FieldValidationError(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    code: str | None = None
    field: str
    message: str


class FreezeWindowScope(
    RootModel[Literal['all_production', 'financial_only', 'selected_departments']]
):
    root: Literal['all_production', 'financial_only', 'selected_departments']


class GlobalReconciliationSummary(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    amount_cents: AmountCents | None
    dispatched_at: str
    external_op_id: str
    failure_reason: str
    operation_label: str
    organization_id: str
    organization_name: str
    run_id: str
    target_system: str
    workflow_code: str


class GraphEdge(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    condition: str | None = None
    id: str
    source: str
    target: str


class Position(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    x: float
    y: float


class ApprovalCeilingCents(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class InviteTokenStatus(RootModel[Literal['valid', 'invalid', 'expired', 'used']]):
    root: Literal['valid', 'invalid', 'expired', 'used']


class InvoiceRecord(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    amount_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    id: str
    month_label: str
    status: Literal['paid', 'open']


class JsonValue(
    RootModel[
        Optional[
            Union[
                str,
                float,
                bool,
                list[Optional["JsonValue"]],
                dict[str, Optional["JsonValue"]],
            ]
        ]
    ]
):
    root: Optional[
        Union[
            str,
            float,
            bool,
            list[Optional["JsonValue"]],
            dict[str, Optional["JsonValue"]],
        ]
    ]


class LoginResult2(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    challenge_id: Annotated[str, Field(min_length=1)]
    expires_at: Annotated[str, Field(min_length=1)]
    methods: Annotated[list[Literal['totp']], Field(min_length=1)]
    status: Literal['mfa_required']


class McpAuthMethod(RootModel[Literal['oauth_2_1', 'static_header', 'secret_ref']]):
    root: Literal['oauth_2_1', 'static_header', 'secret_ref']


class McpDataClassification(
    RootModel[
        Literal['public_operational', 'internal_business', 'fiscal_pii_restricted']
    ]
):
    root: Literal['public_operational', 'internal_business', 'fiscal_pii_restricted']


class McpDomainAllowlistRule(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    domain_pattern: str
    id: str
    note: str
    status: Literal['allowed', 'blocked']
    updated_at: str
    updated_by: str


class McpInputRequiredBehavior(RootModel[Literal['create_human_pending', 'fail_step']]):
    root: Literal['create_human_pending', 'fail_step']


class McpToolChangeKind(RootModel[Literal['description_changed', 'schema_changed']]):
    root: Literal['description_changed', 'schema_changed']


class McpToolPermissionMode(
    RootModel[Literal['read_only', 'propose_with_approval', 'execute_governed']]
):
    root: Literal['read_only', 'propose_with_approval', 'execute_governed']


class McpToolSuspensionScope(
    RootModel[Literal['none', 'agents_only', 'flows_and_agents']]
):
    root: Literal['none', 'agents_only', 'flows_and_agents']


class McpTransportKind(
    RootModel[Literal['streamable_http', 'on_prem_gateway_planned']]
):
    root: Literal['streamable_http', 'on_prem_gateway_planned']


class MemberActivityEventKind(
    RootModel[
        Literal[
            'run_triggered',
            'approval_decided',
            'approval_escalated',
            'quarantine_resolved',
            'reconciliation_executed',
        ]
    ]
):
    root: Literal[
        'run_triggered',
        'approval_decided',
        'approval_escalated',
        'quarantine_resolved',
        'reconciliation_executed',
    ]


class MemberUsageBreakdown(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    ai_spend_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    approvals_decided: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    member_name: str
    runs_triggered: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class MfaEnrollment(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    expires_at: Annotated[str, Field(min_length=1)]
    otpauth_uri: Annotated[str, Field(min_length=1)]
    secret_preview: Annotated[str, Field(min_length=1)]


class MfaPolicy(RootModel[Literal['optional', 'admins_only', 'required_all']]):
    root: Literal['optional', 'admins_only', 'required_all']


class NavigationCounts(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    inbox_pending: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    runs_attention: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class NodeCategory(
    RootModel[Literal['trigger', 'logic', 'data', 'action', 'ai', 'governance']]
):
    root: Literal['trigger', 'logic', 'data', 'action', 'ai', 'governance']


class NodeInputMapping(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    expression: str
    source_node_id: str | None = None
    target_field: str


class NodeKind(
    RootModel[
        Literal[
            'source',
            'deterministic',
            'ai_agent',
            'decision',
            'approval',
            'action',
            'terminal',
        ]
    ]
):
    root: Literal[
        'source',
        'deterministic',
        'ai_agent',
        'decision',
        'approval',
        'action',
        'terminal',
    ]


class NodeOutputField(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    example: str
    key: str
    label: str
    type: str


class NodeTestResult(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    duration_ms: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    node_id: str
    node_label: str
    output_payload: dict[str, JsonValue | None]
    resolved_input: dict[str, JsonValue | None]
    simulation_notice: str
    status: Literal['succeeded', 'warning']
    tested_at: str
    warnings: list[str]
    workflow_id: str


class NotificationKind(
    RootModel[
        Literal['reconciliation', 'approval_sla', 'quarantine', 'quota_alert', 'system']
    ]
):
    root: Literal[
        'reconciliation', 'approval_sla', 'quarantine', 'quota_alert', 'system'
    ]


class NotificationPreferences(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    daily_digest: bool
    reconciliation_immediate: bool
    sla_email: bool


class NotificationSeverity(RootModel[Literal['critical', 'warning', 'info']]):
    root: Literal['critical', 'warning', 'info']


class OAuthInitiationResult(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    authorization_url: str
    connection_id: str
    connector_slug: str
    expires_at: str
    notice: str
    simulated: bool
    state: str
    status: ConnectionStatus


class ActiveAutomations(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    total: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    value: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class ByDepartmentItem(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    count: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    department: str
    label: str


class SparkItem(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class EligibleRuns(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    previous: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    spark: list[SparkItem]
    value: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class Health(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    succeeded: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    total: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class HeatmapItem(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class HumanPending(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    reconciliation: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    sla_near: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    spark: list[SparkItem]
    value: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class SimulatedHours(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    ai_cost_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    spark: list[SparkItem]
    value_tenths: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class OrganizationAdminUsageRow(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    active_members: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    active_workflows: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    ai_spend_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    error_rate_tenths: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    failed_runs: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    open_reconciliations: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    organization_id: str
    runs_30d: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    total_runs: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class OrganizationEntitlements(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    ai_billing_mode: AiBillingMode
    contract_label: str
    enabled_modules: list[EnabledPlatformModule]
    external_contract_ref: str | None = None
    max_active_agents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    max_active_flows: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    monthly_ai_budget_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    monthly_run_limit: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    updated_at: str


class OrganizationMemberStatus(RootModel[Literal['active', 'invited', 'disabled']]):
    root: Literal['active', 'invited', 'disabled']


class OrganizationPlan(RootModel[Literal['starter', 'growth', 'enterprise']]):
    root: Literal['starter', 'growth', 'enterprise']


class OrganizationSegment(
    RootModel[Literal['varejo', 'contabil', 'comercial', 'financeiro', 'servicos']]
):
    root: Literal['varejo', 'contabil', 'comercial', 'financeiro', 'servicos']


class OrganizationStatus(RootModel[Literal['active', 'trial', 'suspended']]):
    root: Literal['active', 'trial', 'suspended']


class OrganizationSummary(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    cnpj: str
    created_at: str
    deleted_at: str | None = None
    entitlements: OrganizationEntitlements | None = None
    id: str
    monthly_ai_budget_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    monthly_run_limit: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    name: str
    plan: OrganizationPlan
    segment: OrganizationSegment
    slug: str
    status: OrganizationStatus


class OverviewPeriod(RootModel[Literal['today', '7d', '30d']]):
    root: Literal['today', '7d', '30d']


class PageRequest(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    cursor: str | None = None
    limit: Annotated[int | None, Field(ge=-9007199254740991, le=9007199254740991)] = (
        None
    )
    search: str | None = None


class Changes(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    agent_id: str | None = None
    capability_key: str | None = None
    category: NodeCategory | None = None
    config: dict[str, str | float | bool | None] | None = None
    connection_id: str | None = None
    connector_slug: str | None = None
    description: str | None = None
    input_mappings: list[NodeInputMapping] | None = None
    kind: NodeKind | None = None
    label: str | None = None
    model_id: str | None = None
    output_schema: list[NodeOutputField] | None = None
    position: Position | None = None
    provider_id: str | None = None
    subtype: str | None = None


class PatchOp2(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    changes: Changes
    node_id: str
    op: Literal['update_node']


class PatchOp3(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    node_id: str
    op: Literal['remove_node']


class PatchOp4(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    edge: GraphEdge
    op: Literal['add_edge']


class PatchOp5(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    edge_id: str
    op: Literal['remove_edge']


class Changes1(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    description: str | None = None
    name: str | None = None


class PatchOp6(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    changes: Changes1
    op: Literal['update_metadata']


class PermissionKey(
    RootModel[
        Literal[
            'inbox.view',
            'approvals.decide',
            'quarantine.resolve',
            'reconciliation.execute',
            'workflows.view',
            'workflows.edit',
            'workflows.publish',
            'runs.view',
            'integrations.manage',
            'ai_providers.manage',
            'agents.manage',
            'team.manage',
            'billing.view',
            'settings.manage',
        ]
    ]
):
    root: Literal[
        'inbox.view',
        'approvals.decide',
        'quarantine.resolve',
        'reconciliation.execute',
        'workflows.view',
        'workflows.edit',
        'workflows.publish',
        'runs.view',
        'integrations.manage',
        'ai_providers.manage',
        'agents.manage',
        'team.manage',
        'billing.view',
        'settings.manage',
    ]


ConnectorActiveOrgsAdditionalProperty = TypeAliasType(
    "ConnectorActiveOrgsAdditionalProperty",
    Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)],
)


class PlatformAdminDetails(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    audit_logs: list[AdminAuditLogEntry]
    connector_active_orgs: dict[str, ConnectorActiveOrgsAdditionalProperty]
    open_reconciliations: list[GlobalReconciliationSummary]
    org_usage: list[OrganizationAdminUsageRow]


class PlatformOverviewMetrics(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    active_organizations: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    open_reconciliations_global: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    open_support_tickets: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    suspended_organizations: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    total_ai_spend_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    total_organizations: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    total_runs_30d: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    trial_organizations: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]


class PlatformRole(
    RootModel[Literal['super_admin', 'org_admin', 'manager', 'operator']]
):
    root: Literal['super_admin', 'org_admin', 'manager', 'operator']


class QuarantineRow(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    amount_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    error_code: str
    expected_rule: str
    field: str
    id: str
    line_number: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    raw_value: str
    reason: str
    sku: str
    source_ref: str


class QueueKind(RootModel[Literal['approval', 'quarantine', 'reconciliation']]):
    root: Literal['approval', 'quarantine', 'reconciliation']


class ReconcileAction(
    RootModel[
        Literal[
            'verify_remote', 'mark_already_committed', 'authorize_single_retry', 'abort'
        ]
    ]
):
    root: Literal[
        'verify_remote', 'mark_already_committed', 'authorize_single_retry', 'abort'
    ]


class ReconcileAuditEntry(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    action: ReconcileAction
    at: str
    note: str | None = None
    remote_ref: str | None = None


class RemoteVerificationResult(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    checked_at: str
    remote_found: bool
    remote_status: str
    suggested_remote_ref: str | None
    summary: str


class DurationMs(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class RunMode(RootModel[Literal['simulation', 'shadow', 'production']]):
    root: Literal['simulation', 'shadow', 'production']


class RunStatus(
    RootModel[
        Literal[
            'queued',
            'running',
            'waiting_approval',
            'requires_reconciliation',
            'succeeded',
            'failed',
            'cancelled',
            'expired',
        ]
    ]
):
    root: Literal[
        'queued',
        'running',
        'waiting_approval',
        'requires_reconciliation',
        'succeeded',
        'failed',
        'cancelled',
        'expired',
    ]


class RunStatusGroup(
    RootModel[Literal['waiting_action', 'reconciliation', 'failed_other']]
):
    root: Literal['waiting_action', 'reconciliation', 'failed_other']


class RunStatusQuery(
    RootModel[
        Literal[
            'queued',
            'running',
            'waiting_approval',
            'requires_reconciliation',
            'succeeded',
            'failed',
            'cancelled',
            'expired',
            'waiting_action',
            'reconciliation',
            'failed_other',
        ]
    ]
):
    root: Literal[
        'queued',
        'running',
        'waiting_approval',
        'requires_reconciliation',
        'succeeded',
        'failed',
        'cancelled',
        'expired',
        'waiting_action',
        'reconciliation',
        'failed_other',
    ]


class RunSummary(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    amount_decimal: str | None
    duration_ms: DurationMs | None = None
    estimated_ai_cost_cents: Annotated[
        int | None, Field(ge=-9007199254740991, le=9007199254740991)
    ] = None
    finished_at: str | None
    has_open_quarantine: bool | None = None
    has_pending_approval: bool | None = None
    has_uncertain_external_op: bool | None = None
    id: str
    mode: RunMode
    organization_id: str | None = None
    pending_summary: str | None = None
    reference: str
    started_at: str
    status: RunStatus
    workflow_code: str
    workflow_id: str
    workflow_name: str
    workflow_version: str | None = None


class SeriesPoint(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    current_interventions: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    current_runs: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    label: str
    previous_interventions: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    previous_runs: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class SessionUser(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    active_organization_id: str
    approval_ceiling_cents: ApprovalCeilingCents | None
    department_ids: list[str]
    email: str
    id: str
    name: str
    organization_ids: list[str]
    platform_role: PlatformRole
    role_id: str


class SsoProvider(
    RootModel[Literal['none', 'okta', 'microsoft_entra', 'google_workspace_saml']]
):
    root: Literal['none', 'okta', 'microsoft_entra', 'google_workspace_saml']


class StartSsoResult(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    authorization_url: Annotated[str, Field(min_length=1)]


class StepAuditKind(
    RootModel[Literal['approval', 'quarantine', 'reconciliation', 'system']]
):
    root: Literal['approval', 'quarantine', 'reconciliation', 'system']


class StepAuditNote(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    actor: str
    at: str
    justification: str | None = None
    kind: StepAuditKind
    remote_ref: str | None = None
    summary: str


class ReplenishmentPolicy(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    budget_cap_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    lead_time_days: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    min_lot_qty: float
    supplier_name: str


class TurnoverHistory(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    abc_class: Literal['A', 'B', 'C']
    avg_daily_consumption: float
    consumed_30d: float
    consumed_60d: float
    consumed_90d: float


class WmsPosition(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    coverage_days_decimal: str
    free_stock_qty: float
    in_transit_qty: float
    safety_stock_qty: float
    warehouse: str


class StockTurnoverEvidence(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    divergence_summary: str
    kind: Literal['stock_turnover']
    replenishment_policy: ReplenishmentPolicy
    turnover_history: TurnoverHistory
    wms_position: WmsPosition


class SupportSessionState(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    active: bool
    actor_name: str
    organization_id: str
    organization_name: str
    reason: str
    started_at: str


class SupportTicketSeverity(RootModel[Literal['high', 'medium', 'low']]):
    root: Literal['high', 'medium', 'low']


class SupportTicketStatus(RootModel[Literal['open', 'in_progress', 'resolved']]):
    root: Literal['open', 'in_progress', 'resolved']


class TeamEntity(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    department_id: str
    id: str
    member_ids: list[str]
    name: str
    organization_id: str


class TemplateKind(RootModel[Literal['workflow', 'agent']]):
    root: Literal['workflow', 'agent']


class TemplateSegment(
    RootModel[Literal['varejo', 'contabil', 'comercial', 'financeiro', 'operacoes']]
):
    root: Literal['varejo', 'contabil', 'comercial', 'financeiro', 'operacoes']


class DockReceipt(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    damaged_qty: float
    dock: str
    inspector: str
    receipt_id: str
    received_at: str
    received_qty: float


class NfeXml(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    access_key: str
    billed_qty: float
    invoice_number: str
    issued_at: str
    ncm: str
    unit_price_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class PurchaseOrder(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    buyer: str
    contracted_price_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    ordered_qty: float
    po_number: str
    tolerance_rule: str


class ThreeWayMatchEvidence(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    divergence_summary: str
    dock_receipt: DockReceipt
    kind: Literal['three_way_match']
    nfe_xml: NfeXml
    purchase_order: PurchaseOrder


class TriggerDeliveryMode(RootModel[Literal['webhook', 'polling', 'stream']]):
    root: Literal['webhook', 'polling', 'stream']


class UserProfile(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    display_name: str
    job_title: str
    mfa_enrolled: bool


class ValidationIssue(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    code: str
    message: str
    node_id: str | None = None
    severity: Literal['error', 'warning']


class ValidationSource(RootModel[Literal['server_compiler']]):
    root: Literal['server_compiler']


class VariableEnvironment(RootModel[Literal['all', 'draft', 'shadow', 'production']]):
    root: Literal['all', 'draft', 'shadow', 'production']


class VerticeSchemaFormat(
    RootModel[
        Literal[
            'date',
            'date-time',
            'email',
            'uri',
            'decimal',
            'cpf_cnpj',
            'multiline',
            'json',
        ]
    ]
):
    root: Literal[
        'date', 'date-time', 'email', 'uri', 'decimal', 'cpf_cnpj', 'multiline', 'json'
    ]


class VerticeSchemaType(
    RootModel[Literal['object', 'string', 'number', 'integer', 'boolean', 'array']]
):
    root: Literal['object', 'string', 'number', 'integer', 'boolean', 'array']


class WorkflowCreationOrigin(
    RootModel[
        Literal[
            'blank_assistant',
            'template_three_way_match',
            'template_anti_rupture_curve_a',
        ]
    ]
):
    root: Literal[
        'blank_assistant', 'template_three_way_match', 'template_anti_rupture_curve_a'
    ]


class BudgetCapCents(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class Spark7dItem(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class SuccessRate7dTenths(RootModel[int]):
    root: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class WorkflowStatus(
    RootModel[Literal['draft_only', 'shadow', 'published', 'archived']]
):
    root: Literal['draft_only', 'shadow', 'published', 'archived']


class WorkflowSummary(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    active_version: str | None
    ai_node_count: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    code: str
    deleted_at: str | None = None
    department: str
    description: str
    deterministic_node_count: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    has_run_history: bool
    id: str
    name: str
    node_count: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    organization_id: str | None = None
    owner: str
    revision: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    runs_7d_count: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    spark_7d: list[Spark7dItem]
    status: WorkflowStatus
    success_rate_7d_tenths: SuccessRate7dTenths | None
    updated_at: str


class AgentLinkedWorkflow(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    code: str
    id: str
    name: str
    status: WorkflowStatus


class AgentPlaygroundMessage(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    content: str
    created_at: str
    estimated_cost_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    estimated_tokens: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    id: str
    role: Literal['user', 'assistant']
    simulated_delegation: list[str] | None = None
    simulated_tool_calls: list[AgentPlaygroundSimulatedToolCall] | None = None
    would_pause_for_approval: bool | None = None


class AgentToolBinding(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    capability_key: str
    connection_id: str
    connector_slug: str
    permission_mode: AgentToolPermissionMode


class AiApiKeyRecord(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    estimated_spend_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    estimated_tokens_30d: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    id: str
    label: str
    last_check_note: str | None = None
    last_checked_at: str | None
    masked_key: str
    monthly_budget_cents: MonthlyBudgetCents | None
    scope: AiApiKeyScope
    status: AiApiKeyStatus


class AiFallbackPolicy(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    enabled: bool
    ordered_chain: list[AiFallbackChainEntry]
    organization_id: str
    trigger_on: list[AiFallbackTrigger]


class AiProviderConfig(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    available_models: list[AiModelOption]
    base_url: str | None = None
    default_model_id: str
    display_name: str
    estimated_spend_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    estimated_tokens_30d: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    id: str
    is_default_provider: bool
    keys: list[AiApiKeyRecord]
    kind: AiProviderKind
    latency_p50_ms: LatencyP50Ms | None
    monthly_budget_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    monthly_token_limit: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    organization_id: str
    status: AiProviderStatus


class ApiErrorDetails(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    blocking_dependencies: list[BlockingDependency] | None = None
    retry_after_seconds: Annotated[int | None, Field(ge=0, le=9007199254740991)] = None


class ApprovalItemEvidence(RootModel[ThreeWayMatchEvidence | StockTurnoverEvidence]):
    root: ThreeWayMatchEvidence | StockTurnoverEvidence


class AuthenticatedSession(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    active_organization: OrganizationSummary
    authenticated: Literal[True]
    available_organizations: list[OrganizationSummary]
    ceo_session_unlocked: bool | None = None
    expires_at: Annotated[str, Field(min_length=1)]
    support_session: SupportSessionState | None = None
    user: SessionUser


class CapacityRevisionRequest(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    created_at: str
    id: str
    notes: str
    organization_id: str
    requested_max_agents: Annotated[
        int | None, Field(ge=-9007199254740991, le=9007199254740991)
    ] = None
    requested_max_flows: Annotated[
        int | None, Field(ge=-9007199254740991, le=9007199254740991)
    ] = None
    requested_modules: list[EnabledPlatformModule] | None = None
    requested_monthly_runs: Annotated[
        int | None, Field(ge=-9007199254740991, le=9007199254740991)
    ] = None
    status: CapacityRevisionRequestStatus


class ConfirmMfaEnrollmentResult(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    profile: UserProfile
    recovery_codes: Annotated[list[str], Field(max_length=10, min_length=10)]


class ConnectorConfigField(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    helper_text: str | None = None
    key: str
    label: str
    options: list[str] | None = None
    placeholder: str | None = None
    required: bool
    type: ConnectorConfigFieldType


class CustomRoleEntity(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    base_role: PlatformRole
    default_approval_ceiling_cents: DefaultApprovalCeilingCents | None
    id: str
    is_system: bool
    name: str
    organization_id: str
    permissions: list[PermissionKey]


class EnvironmentVariable(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    description: str
    environment: VariableEnvironment
    id: str
    is_secret: bool
    key: str
    organization_id: str
    updated_at: str
    used_in_connection_ids: list[str] | None = None
    used_in_workflow_ids: list[str]
    used_in_workflows: list[EnvironmentVariableWorkflowRef] | None = None
    value_preview: str


class ErrorEnvelope(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    code: ApiErrorCode
    details: ApiErrorDetails | None = None
    field_errors: list[FieldValidationError] | None = None
    message: str
    request_id: str | None = None


class ExternalOp(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    amount_cents: AmountCents | None
    audit_log: list[ReconcileAuditEntry]
    dispatched_at: str
    failure_reason: str
    id: str
    idempotency_key: str
    last_verification: RemoteVerificationResult | None
    operation_label: str
    organization_id: str | None = None
    remote_ref: str | None
    revision: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    run_id: str
    status: Literal['uncertain', 'committed', 'retry_authorized', 'aborted']
    target_system: str
    workflow_code: str


class FreezeWindowEntity(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    active: bool
    department_ids: list[str] | None = None
    ends_at: str
    id: str
    organization_id: str
    reason: str
    scope: FreezeWindowScope
    starts_at: str
    title: str


class GraphNode(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    agent_id: str | None = None
    capability_key: str | None = None
    category: NodeCategory | None = None
    config: dict[str, str | float | bool | None]
    connection_id: str | None = None
    connector_slug: str | None = None
    description: str | None = None
    id: str
    input_mappings: list[NodeInputMapping] | None = None
    kind: NodeKind
    label: str
    model_id: str | None = None
    output_schema: list[NodeOutputField] | None = None
    position: Position
    provider_id: str | None = None
    subtype: str | None = None


class InviteTokenResolution(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    approval_ceiling_cents: ApprovalCeilingCents | None = None
    invited_email: str | None = None
    invited_name: str | None = None
    organization_id: str | None = None
    organization_name: str | None = None
    role: PlatformRole | None = None
    role_name: str | None = None
    segment: OrganizationSegment | None = None
    status: InviteTokenStatus
    token: str


class LoginResult1(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    session: AuthenticatedSession
    status: Literal['authenticated']


class LoginResult3(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    session: AuthenticatedSession
    status: Literal['mfa_enrollment_required']


class LoginResult(RootModel[LoginResult1 | LoginResult2 | LoginResult3]):
    root: LoginResult1 | LoginResult2 | LoginResult3


class MemberActivityEvent(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    amount_cents: AmountCents | None = None
    at: str
    detail: str
    id: str
    kind: MemberActivityEventKind
    run_id: str | None = None
    title: str
    workflow_code: str | None = None


class MemberActivitySummary(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    ai_spend_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    ai_tokens_used: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    approvals_decided: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    member_email: str
    member_id: str
    member_name: str
    platform_role: PlatformRole
    quarantines_resolved: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    recent_events: list[MemberActivityEvent]
    reconciliations_executed: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    role_name: str
    runs_triggered: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class NotificationItem(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    created_at: str
    description: str
    id: str
    kind: NotificationKind
    organization_id: str
    read: bool
    severity: NotificationSeverity
    target_route: str
    title: str


class OperationalQueueItem(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    amount_decimal: str | None
    detail: str
    due_at: str | None
    id: str
    kind: QueueKind
    mode: RunMode
    ref_id: str
    revision: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    run_id: str
    run_status: RunStatus
    sla_near: bool
    title: str
    workflow_code: str


class OperationsOverview(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    active_automations: ActiveAutomations
    by_department: list[ByDepartmentItem]
    eligible_runs: EligibleRuns
    from_: Annotated[str | None, Field(alias='from')] = None
    health: Health
    heatmap: list[list[HeatmapItem]]
    human_pending: HumanPending
    period: OverviewPeriod
    queue: list[OperationalQueueItem]
    range_label: str | None = None
    reference_at: str
    series: list[SeriesPoint]
    simulated_hours: SimulatedHours
    to: str | None = None
    tz: str | None = None


class OrgSecuritySettings(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    mfa_policy: MfaPolicy
    organization_id: str
    session_timeout_minutes: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    sod_enforced: bool
    sso_domain: str
    sso_enabled: bool
    sso_provider: SsoProvider


class OrganizationMember(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    approval_ceiling_cents: ApprovalCeilingCents | None
    delegate_member_id: str | None
    department_ids: list[str]
    email: str
    id: str
    invite_token: str | None = None
    last_active_at: str | None
    mfa_enabled: bool
    name: str
    organization_id: str
    platform_role: PlatformRole
    role_id: str
    role_name: str
    status: OrganizationMemberStatus
    team_ids: list[str]


class OrganizationUsageSummary(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    active_agents: Annotated[
        int | None, Field(ge=-9007199254740991, le=9007199254740991)
    ] = None
    active_members: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    active_workflows: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    agents_limit: Annotated[
        int | None, Field(ge=-9007199254740991, le=9007199254740991)
    ] = None
    ai_budget_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    ai_spend_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    ai_tokens_used: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    billing_cycle_label: str
    by_department: list[DepartmentUsageBreakdown]
    by_user: list[MemberUsageBreakdown]
    capacity_revision_requests: list[CapacityRevisionRequest] | None = None
    entitlements: OrganizationEntitlements | None = None
    invoices: list[InvoiceRecord]
    members_limit: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    organization_id: str
    plan: OrganizationPlan
    runs_limit: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    runs_used: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    workflows_limit: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class PatchOp1(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    node: GraphNode
    op: Literal['add_node']


class PatchOp(
    RootModel[PatchOp1 | PatchOp2 | PatchOp3 | PatchOp4 | PatchOp5 | PatchOp6]
):
    root: PatchOp1 | PatchOp2 | PatchOp3 | PatchOp4 | PatchOp5 | PatchOp6


class QuarantineRecord(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    amount_decimal: str | None
    detected_at: str
    discard_justification: str | None = None
    id: str
    organization_id: str | None = None
    reason: str
    resolution_justification: str | None = None
    resolved_at: str | None = None
    revision: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    rows: list[QuarantineRow]
    run_id: str
    status: Literal['open', 'released', 'discarded']
    target_system: str
    title: str
    total_rows_ingested: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    valid_rows_forwarded: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    workflow_code: str


class RunStep(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    audit_notes: list[StepAuditNote] | None = None
    duration_ms: DurationMs | None = None
    finished_at: str | None
    idempotency_key: str | None = None
    input_payload: dict[str, JsonValue | None] | None = None
    label: str
    node_id: str
    node_kind: NodeKind | None = None
    output_payload: dict[str, JsonValue | None] | None = None
    output_summary: str | None = None
    quarantine_port: bool | None = None
    quarantined_rows_count: Annotated[
        int | None, Field(ge=-9007199254740991, le=9007199254740991)
    ] = None
    started_at: str | None
    status: RunStatus


class SessionState(RootModel[AuthenticatedSession | AnonymousSession]):
    root: AuthenticatedSession | AnonymousSession


class SsoDiscoveryResult(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    organization_name: Annotated[str | None, Field(min_length=1)] = None
    provider: SsoProvider | None = None
    sso_enabled: bool


class SupportTicket(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    created_at: str
    id: str
    organization_id: str
    organization_name: str
    severity: SupportTicketSeverity
    status: SupportTicketStatus
    subject: str


class TemplateItem(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    ai_nodes_count: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    deterministic_nodes_count: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    estimated_setup_minutes: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    highlights: list[str]
    id: str
    kind: TemplateKind
    name: str
    preview_steps: list[str]
    required_connector_slugs: list[str]
    segment: TemplateSegment
    short_description: str


class ValidationReport(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    checked_at: str
    issues: list[ValidationIssue]
    revision: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    valid: bool
    validation_source: ValidationSource
    workflow_id: str


class VerticeSchemaProperty(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    default: str | float | bool | None = None
    description: str | None = None
    enum: list[str] | None = None
    format: VerticeSchemaFormat | None = None
    items: VerticeSchemaProperty | None = None
    placeholder: str | None = None
    properties: dict[str, VerticeSchemaProperty] | None = None
    required: list[str] | None = None
    title: str | None = None
    type: VerticeSchemaType


class WorkflowGraph(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    edges: list[GraphEdge]
    nodes: list[GraphNode]


class WorkflowVersionRecord(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    graph: WorkflowGraph
    revision: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    saved_at: str
    status: WorkflowStatus
    summary: str


class AgentEntity(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    code: str
    delegated_agent_ids: list[str]
    deleted_at: str | None = None
    department_label: str
    description: str
    id: str
    instructions: str
    linked_workflows: list[AgentLinkedWorkflow] | None = None
    memory_config: AgentMemoryConfig
    model_id: str | None
    name: str
    organization_id: str
    provider_id: str | None
    revision: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    role_kind: AgentRoleKind
    shared_with: AgentShareScope
    status: AgentStatus
    structured_output_rules: str | None = None
    temperature_tenths: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    tone: AgentTone
    tool_bindings: list[AgentToolBinding]
    updated_at: str
    used_in_workflow_ids: list[str]
    versions: list[AgentVersionSnapshot]


class ApprovalBatchItem(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    approved_qty: float
    approved_qty_decimal: str
    description: str
    evidence: ApprovalItemEvidence
    id: str
    selected: bool
    sku: str
    suggested_qty: float
    unit: str
    unit_price_cents: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]


class InstalledTemplateResult2(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    agent: AgentEntity
    created_id: str
    kind: Literal['agent']
    target_route: str
    template_id: str


class RunDetail(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    amount_decimal: str | None
    duration_ms: DurationMs | None = None
    estimated_ai_cost_cents: Annotated[
        int | None, Field(ge=-9007199254740991, le=9007199254740991)
    ] = None
    finished_at: str | None
    has_open_quarantine: bool | None = None
    has_pending_approval: bool | None = None
    has_uncertain_external_op: bool | None = None
    id: str
    idempotency_key: str
    mode: RunMode
    organization_id: str | None = None
    pending_summary: str | None = None
    reference: str
    started_at: str
    status: RunStatus
    steps: list[RunStep]
    workflow_code: str
    workflow_id: str
    workflow_name: str
    workflow_version: str | None = None


class VerticeSchema(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    additionalProperties: bool | None = None
    properties: dict[str, VerticeSchemaProperty]
    required: list[str] | None = None
    type: Literal['object']


class WorkflowDetail(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    active_version: str | None
    ai_node_count: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    assistant_starter_prompt: str | None = None
    budget_cap_cents: BudgetCapCents | None
    code: str
    created_from: WorkflowCreationOrigin | None = None
    currency: Literal['BRL']
    deleted_at: str | None = None
    department: str
    description: str
    deterministic_node_count: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    graph: WorkflowGraph
    has_run_history: bool
    id: str
    last_edited_by_email: str | None = None
    name: str
    node_count: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    organization_id: str | None = None
    owner: str
    revision: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    runs_7d_count: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    spark_7d: list[Spark7dItem]
    status: WorkflowStatus
    success_rate_7d_tenths: SuccessRate7dTenths | None
    updated_at: str
    versions: list[WorkflowVersionRecord] | None = None


class Approval(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    amount_decimal: str | None
    approved_total_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    decided_at: str | None = None
    decision_comment: str | None = None
    decision_idempotency_key: str | None = None
    escalated_at: str | None = None
    escalated_by_name: str | None = None
    escalated_to_name: str | None = None
    escalated_to_role: Literal['manager', 'org_admin'] | None = None
    escalation_reason: str | None = None
    expected_preview_sha256: str
    id: str
    items: list[ApprovalBatchItem]
    justification: str | None = None
    mode: RunMode
    organization_id: str | None = None
    reason: str
    requested_at: str
    revision: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    run_id: str
    sla_due_at: str
    status: ApprovalStatus
    suggested_total_cents: Annotated[
        int, Field(ge=-9007199254740991, le=9007199254740991)
    ]
    target_system: str
    title: str
    workflow_code: str


class InstalledTemplateResult1(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    created_id: str
    kind: Literal['workflow']
    target_route: str
    template_id: str
    workflow: WorkflowDetail


class InstalledTemplateResult(
    RootModel[InstalledTemplateResult1 | InstalledTemplateResult2]
):
    root: InstalledTemplateResult1 | InstalledTemplateResult2


class McpDiscoveredTool(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    description: str
    description_hash: str
    input_schema: VerticeSchema
    key: str
    label: str
    output_schema: VerticeSchema
    sample_output_fields: list[ConnectorCapabilityOutputField]
    schema_hash: str
    server_risk_hint: CapabilityRiskProfile


class McpServerDiscoveryResult(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    detected_auth_method: McpAuthMethod
    discovered_at: str
    notice: str
    protocol_version: str
    resources_count: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    server_name: str
    server_version: str
    simulated: bool
    tools: list[McpDiscoveredTool]


class McpToolSchemaChange(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    detected_at: str
    kind: McpToolChangeKind
    next_description: str
    next_input_schema: VerticeSchema
    next_schema_hash: str
    previous_description: str
    previous_input_schema: VerticeSchema
    previous_schema_hash: str
    reason: str
    suspension_scope: McpToolSuspensionScope
    tool_key: str
    tool_label: str


class McpToolPolicy(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    approved_description_hash: str
    approved_schema_hash: str
    confirmed_risk_profile: CapabilityRiskProfile
    enabled: bool
    max_calls_per_run: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    on_input_required: McpInputRequiredBehavior
    pending_change: McpToolSchemaChange | None = None
    permission_mode: McpToolPermissionMode
    risk_confirmed_by_admin: bool
    suspension_scope: McpToolSuspensionScope
    tool_key: str


class ConnectorCapability(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    deprecated: bool | None = None
    description: str
    http_method: CustomHttpMethod | None = None
    http_path: str | None = None
    input_schema: VerticeSchema
    key: str
    kind: Literal['trigger', 'action']
    label: str
    mcp_policy: McpToolPolicy | None = None
    monetary_amount_field: str | None = None
    output_schema: VerticeSchema | None = None
    risk_profile: CapabilityRiskProfile
    sample_output_fields: list[ConnectorCapabilityOutputField]
    schema_hash: str
    source: CapabilitySource
    trigger_delivery: TriggerDeliveryMode | None = None


class ConnectorDefinition(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    auth_type: ConnectorAuthType
    availability: ConnectorAvailability
    capabilities: list[ConnectorCapability]
    category: ConnectorCategory
    config_fields: list[ConnectorConfigField]
    docs_notes: str
    icon_key: str
    name: str
    scopes: list[str]
    short_description: str
    slug: str


class McpServerMetadata(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    allows_fiscal_pii: bool
    auth_method: McpAuthMethod
    data_classification: McpDataClassification
    discovered_at: str
    endpoint_url: str
    protocol_version: str
    resources_count: Annotated[int, Field(ge=-9007199254740991, le=9007199254740991)]
    server_name: str
    server_version: str
    tool_policies: dict[str, McpToolPolicy]
    transport: McpTransportKind


class ConnectorConnection(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
    )
    account_label: str
    auth_type: ConnectorAuthType
    config_summary: dict[str, str]
    connector_slug: str
    created_at: str
    credential_expires_at: str | None = None
    environment: ConnectionEnvironment
    id: str
    last_test_note: str | None
    last_tested_at: str | None
    masked_credential_preview: str
    mcp_metadata: McpServerMetadata | None = None
    organization_id: str
    scopes: list[str]
    status: ConnectionStatus
    usage_agent_ids: list[str] | None = None
    usage_workflow_ids: list[str]


JsonValue.model_rebuild()
VerticeSchemaProperty.model_rebuild()
