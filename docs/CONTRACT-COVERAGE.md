# Cobertura do Contrato OpenAPI

Arquivo gerado por `uv run python scripts/contract_coverage.py`.

## Resumo

| Métrica | Valor |
| --- | ---: |
| Implementadas | 0 |
| Pendentes | 125 |
| Total | 125 |
| Cobertura | 0.0% |

## Por módulo

| Módulo | Implementadas | Pendentes | Total |
| --- | ---: | ---: | ---: |
| 5.1 Sessão, Conta, MFA, SSO & Multi-Tenant | 0 | 22 | 22 |
| 5.2 Automações / Workflows | 0 | 10 | 10 |
| 5.3 Execuções, Aprovações, Quarentena & Reconciliação | 0 | 15 | 15 |
| 5.4 Integrações & Variáveis | 0 | 17 | 17 |
| 5.5 Provedores de IA & Agentes | 0 | 17 | 17 |
| 5.6 Equipe, Governança, Templates, Notificações & Cotas | 0 | 26 | 26 |
| 5.7 Painel Executivo Vértice (Admin) | 0 | 9 | 9 |
| 5.8 Servidores MCP Governados | 0 | 9 | 9 |

## Operações

| Status | operationId | Método | Path | Acesso | Org Header | Idempotente | If-Match |
| --- | --- | --- | --- | --- | :---: | :---: | :---: |
| Pendente | `resolveInviteToken` | `GET` | `/api/v1/auth/invites/{token}` | `public` | Não | Não | Não |
| Pendente | `acceptInvite` | `POST` | `/api/v1/auth/invites/{token}/accept` | `public` | Não | Não | Não |
| Pendente | `login` | `POST` | `/api/v1/auth/login` | `public` | Não | Não | Não |
| Pendente | `logout` | `POST` | `/api/v1/auth/logout` | `public` | Sim | Não | Não |
| Pendente | `verifyMfaChallenge` | `POST` | `/api/v1/auth/mfa/verify` | `public` | Não | Não | Não |
| Pendente | `requestPasswordReset` | `POST` | `/api/v1/auth/password-reset` | `public` | Não | Não | Não |
| Pendente | `confirmPasswordReset` | `POST` | `/api/v1/auth/password-reset/confirm` | `public` | Não | Não | Não |
| Pendente | `renewSession` | `POST` | `/api/v1/auth/session/renew` | `authenticated` | Sim | Não | Não |
| Pendente | `discoverSso` | `POST` | `/api/v1/auth/sso/discover` | `public` | Não | Não | Não |
| Pendente | `startSso` | `POST` | `/api/v1/auth/sso/start` | `public` | Não | Não | Não |
| Pendente | `disableMfa` | `POST` | `/api/v1/me/mfa/disable` | `authenticated` | Sim | Não | Não |
| Pendente | `startMfaEnrollment` | `POST` | `/api/v1/me/mfa/enrollment` | `authenticated` | Sim | Não | Não |
| Pendente | `confirmMfaEnrollment` | `POST` | `/api/v1/me/mfa/enrollment/confirm` | `authenticated` | Sim | Não | Não |
| Pendente | `getNotificationPreferences` | `GET` | `/api/v1/me/notification-preferences` | `authenticated` | Sim | Não | Não |
| Pendente | `updateNotificationPreferences` | `PUT` | `/api/v1/me/notification-preferences` | `authenticated` | Sim | Não | Não |
| Pendente | `getMyProfile` | `GET` | `/api/v1/me/profile` | `authenticated` | Sim | Não | Não |
| Pendente | `updateMyProfile` | `PATCH` | `/api/v1/me/profile` | `authenticated` | Sim | Não | Não |
| Pendente | `listOrganizations` | `GET` | `/api/v1/organizations` | `authenticated` | Sim | Não | Não |
| Pendente | `getSession` | `GET` | `/api/v1/session` | `public` | Sim | Não | Não |
| Pendente | `switchOrganization` | `POST` | `/api/v1/session/organization` | `authenticated` | Sim | Não | Não |
| Pendente | `exitCeoSupportMode` | `DELETE` | `/api/v1/session/support-mode` | `super_admin` | Sim | Não | Não |
| Pendente | `enterCeoSupportMode` | `POST` | `/api/v1/session/support-mode` | `super_admin` | Sim | Não | Não |
| Pendente | `listWorkflows` | `GET` | `/api/v1/workflows` | `workflows.view` | Sim | Não | Não |
| Pendente | `createWorkflow` | `POST` | `/api/v1/workflows` | `workflows.edit` | Sim | Não | Não |
| Pendente | `getWorkflow` | `GET` | `/api/v1/workflows/{id}` | `workflows.view` | Sim | Não | Não |
| Pendente | `patchWorkflowDraft` | `PATCH` | `/api/v1/workflows/{id}/draft` | `workflows.edit` | Sim | Não | Sim |
| Pendente | `duplicateWorkflow` | `POST` | `/api/v1/workflows/{id}/duplicate` | `workflows.edit` | Sim | Não | Não |
| Pendente | `transitionWorkflowStatus` | `POST` | `/api/v1/workflows/{id}/status` | `workflows.edit` | Sim | Não | Sim |
| Pendente | `validateWorkflow` | `POST` | `/api/v1/workflows/{id}/validate` | `workflows.view` | Sim | Não | Não |
| Pendente | `restoreWorkflowVersion` | `POST` | `/api/v1/workflows/{id}/versions/{revision}/restore` | `workflows.edit` | Sim | Não | Sim |
| Pendente | `deleteWorkflow` | `DELETE` | `/api/v1/workflows/{workflowId}` | `workflows.edit` | Sim | Não | Não |
| Pendente | `testWorkflowNode` | `POST` | `/api/v1/workflows/{workflowId}/nodes/{nodeId}/test` | `workflows.view` | Sim | Não | Não |
| Pendente | `listApprovals` | `GET` | `/api/v1/approvals` | `inbox.view` | Sim | Não | Não |
| Pendente | `getApproval` | `GET` | `/api/v1/approvals/{id}` | `inbox.view` | Sim | Não | Não |
| Pendente | `decideApproval` | `POST` | `/api/v1/approvals/{id}/decide` | `approvals.decide` | Sim | Sim | Sim |
| Pendente | `escalateApproval` | `POST` | `/api/v1/approvals/{id}/escalate` | `approvals.decide` | Sim | Não | Sim |
| Pendente | `getExternalOp` | `GET` | `/api/v1/external-ops/{idOrRunId}` | `runs.view` | Sim | Não | Não |
| Pendente | `reconcileExternalOp` | `POST` | `/api/v1/external-ops/{idOrRunId}/reconcile` | `reconciliation.execute` | Sim | Sim | Sim |
| Pendente | `getNavigationCounts` | `GET` | `/api/v1/navigation/counts` | `authenticated` | Sim | Não | Não |
| Pendente | `getOperationsOverview` | `GET` | `/api/v1/operations/overview` | `inbox.view` | Sim | Não | Não |
| Pendente | `listQuarantines` | `GET` | `/api/v1/quarantines` | `inbox.view` | Sim | Não | Não |
| Pendente | `getQuarantine` | `GET` | `/api/v1/quarantines/{id}` | `inbox.view` | Sim | Não | Não |
| Pendente | `resolveQuarantine` | `POST` | `/api/v1/quarantines/{id}/resolve` | `quarantine.resolve` | Sim | Sim | Sim |
| Pendente | `listRuns` | `GET` | `/api/v1/runs` | `runs.view` | Sim | Não | Não |
| Pendente | `startRun` | `POST` | `/api/v1/runs` | `workflows.edit` | Sim | Sim | Não |
| Pendente | `getRun` | `GET` | `/api/v1/runs/{id}` | `runs.view` | Sim | Não | Não |
| Pendente | `reconcileRun` | `POST` | `/api/v1/runs/{id}/reconcile` | `reconciliation.execute` | Sim | Sim | Não |
| Pendente | `listConnections` | `GET` | `/api/v1/connections` | `authenticated` | Sim | Não | Não |
| Pendente | `createConnection` | `POST` | `/api/v1/connections` | `integrations.manage` | Sim | Não | Não |
| Pendente | `completeConnectionOAuth` | `POST` | `/api/v1/connections/oauth/complete` | `integrations.manage` | Sim | Não | Não |
| Pendente | `testConnection` | `POST` | `/api/v1/connections/test` | `integrations.manage` | Sim | Não | Não |
| Pendente | `listConnectionCapabilities` | `GET` | `/api/v1/connections/{connectionId}/capabilities` | `authenticated` | Sim | Não | Não |
| Pendente | `refreshConnectionCapabilities` | `POST` | `/api/v1/connections/{connectionId}/capabilities/refresh` | `integrations.manage` | Sim | Não | Não |
| Pendente | `initiateConnectionOAuth` | `POST` | `/api/v1/connections/{connectionId}/oauth/start` | `integrations.manage` | Sim | Não | Não |
| Pendente | `upsertCustomHttpOperation` | `POST` | `/api/v1/connections/{connectionId}/operations` | `integrations.manage` | Sim | Não | Não |
| Pendente | `reauthorizeConnection` | `POST` | `/api/v1/connections/{connectionId}/reauthorize` | `integrations.manage` | Sim | Não | Não |
| Pendente | `listConnectionUsage` | `GET` | `/api/v1/connections/{connectionId}/usage` | `authenticated` | Sim | Não | Não |
| Pendente | `updateConnection` | `PATCH` | `/api/v1/connections/{id}` | `integrations.manage` | Sim | Não | Não |
| Pendente | `disconnectConnection` | `POST` | `/api/v1/connections/{id}/disconnect` | `integrations.manage` | Sim | Não | Não |
| Pendente | `listConnectors` | `GET` | `/api/v1/connectors` | `authenticated` | Sim | Não | Não |
| Pendente | `getConnector` | `GET` | `/api/v1/connectors/{slug}` | `authenticated` | Sim | Não | Não |
| Pendente | `listVariables` | `GET` | `/api/v1/variables` | `authenticated` | Sim | Não | Não |
| Pendente | `upsertVariable` | `POST` | `/api/v1/variables` | `integrations.manage` | Sim | Não | Não |
| Pendente | `deleteVariable` | `DELETE` | `/api/v1/variables/{id}` | `integrations.manage` | Sim | Não | Não |
| Pendente | `listAgents` | `GET` | `/api/v1/agents` | `authenticated` | Sim | Não | Não |
| Pendente | `createAgent` | `POST` | `/api/v1/agents` | `agents.manage` | Sim | Não | Não |
| Pendente | `deleteAgent` | `DELETE` | `/api/v1/agents/{agentId}` | `agents.manage` | Sim | Não | Não |
| Pendente | `getAgent` | `GET` | `/api/v1/agents/{id}` | `authenticated` | Sim | Não | Não |
| Pendente | `updateAgent` | `PATCH` | `/api/v1/agents/{id}` | `agents.manage` | Sim | Não | Sim |
| Pendente | `duplicateAgent` | `POST` | `/api/v1/agents/{id}/duplicate` | `agents.manage` | Sim | Não | Não |
| Pendente | `runAgentPlayground` | `POST` | `/api/v1/agents/{id}/playground` | `agents.manage` | Sim | Não | Não |
| Pendente | `restoreAgentVersion` | `POST` | `/api/v1/agents/{id}/versions/{version}/restore` | `agents.manage` | Sim | Não | Não |
| Pendente | `getAiFallbackPolicy` | `GET` | `/api/v1/ai/fallback-policy` | `authenticated` | Sim | Não | Não |
| Pendente | `saveAiFallbackPolicy` | `PUT` | `/api/v1/ai/fallback-policy` | `ai_providers.manage` | Sim | Não | Não |
| Pendente | `listAiProviders` | `GET` | `/api/v1/ai/providers` | `authenticated` | Sim | Não | Não |
| Pendente | `upsertAiProvider` | `POST` | `/api/v1/ai/providers` | `ai_providers.manage` | Sim | Não | Não |
| Pendente | `deleteAiProvider` | `DELETE` | `/api/v1/ai/providers/{providerId}` | `ai_providers.manage` | Sim | Não | Não |
| Pendente | `setDefaultAiModel` | `PUT` | `/api/v1/ai/providers/{providerId}/default-model` | `ai_providers.manage` | Sim | Não | Não |
| Pendente | `addAiProviderKey` | `POST` | `/api/v1/ai/providers/{providerId}/keys` | `ai_providers.manage` | Sim | Não | Não |
| Pendente | `revokeAiProviderKey` | `DELETE` | `/api/v1/ai/providers/{providerId}/keys/{keyId}` | `ai_providers.manage` | Sim | Não | Não |
| Pendente | `validateAiKeyFormat` | `POST` | `/api/v1/ai/providers/{providerId}/keys/{keyId}/validate` | `ai_providers.manage` | Sim | Não | Não |
| Pendente | `listCapacityRevisionRequests` | `GET` | `/api/v1/capacity-revisions` | `billing.view` | Sim | Não | Não |
| Pendente | `requestCapacityRevision` | `POST` | `/api/v1/capacity-revisions` | `billing.view` | Sim | Não | Não |
| Pendente | `listDepartments` | `GET` | `/api/v1/departments` | `authenticated` | Sim | Não | Não |
| Pendente | `upsertDepartment` | `POST` | `/api/v1/departments` | `team.manage` | Sim | Não | Não |
| Pendente | `deleteDepartment` | `DELETE` | `/api/v1/departments/{id}` | `team.manage` | Sim | Não | Não |
| Pendente | `listFreezeWindows` | `GET` | `/api/v1/governance/freeze-windows` | `authenticated` | Sim | Não | Não |
| Pendente | `upsertFreezeWindow` | `POST` | `/api/v1/governance/freeze-windows` | `settings.manage` | Sim | Não | Não |
| Pendente | `deleteFreezeWindow` | `DELETE` | `/api/v1/governance/freeze-windows/{id}` | `settings.manage` | Sim | Não | Não |
| Pendente | `getOrgSecuritySettings` | `GET` | `/api/v1/governance/security-settings` | `authenticated` | Sim | Não | Não |
| Pendente | `saveOrgSecuritySettings` | `PUT` | `/api/v1/governance/security-settings` | `settings.manage` | Sim | Não | Não |
| Pendente | `listMembers` | `GET` | `/api/v1/members` | `authenticated` | Sim | Não | Não |
| Pendente | `inviteMember` | `POST` | `/api/v1/members/invite` | `team.manage` | Sim | Não | Não |
| Pendente | `updateMember` | `PATCH` | `/api/v1/members/{id}` | `team.manage` | Sim | Não | Não |
| Pendente | `toggleMemberStatus` | `POST` | `/api/v1/members/{id}/toggle-status` | `team.manage` | Sim | Não | Não |
| Pendente | `removeTeamMember` | `DELETE` | `/api/v1/members/{memberId}` | `team.manage` | Sim | Não | Não |
| Pendente | `getMemberActivitySummary` | `GET` | `/api/v1/members/{memberId}/activity` | `team.manage` | Sim | Não | Não |
| Pendente | `listNotifications` | `GET` | `/api/v1/notifications` | `authenticated` | Sim | Não | Não |
| Pendente | `markAllNotificationsRead` | `POST` | `/api/v1/notifications/read-all` | `authenticated` | Sim | Não | Não |
| Pendente | `markNotificationRead` | `POST` | `/api/v1/notifications/{id}/read` | `authenticated` | Sim | Não | Não |
| Pendente | `listRoles` | `GET` | `/api/v1/roles` | `authenticated` | Sim | Não | Não |
| Pendente | `upsertRole` | `POST` | `/api/v1/roles` | `team.manage` | Sim | Não | Não |
| Pendente | `listTeams` | `GET` | `/api/v1/teams` | `authenticated` | Sim | Não | Não |
| Pendente | `upsertTeam` | `POST` | `/api/v1/teams` | `team.manage` | Sim | Não | Não |
| Pendente | `listTemplates` | `GET` | `/api/v1/templates` | `authenticated` | Sim | Não | Não |
| Pendente | `installTemplate` | `POST` | `/api/v1/templates/{templateId}/install` | `workflows.edit` | Sim | Não | Não |
| Pendente | `getOrganizationUsage` | `GET` | `/api/v1/usage` | `billing.view` | Sim | Não | Não |
| Pendente | `updateGlobalConnectorAvailability` | `PATCH` | `/api/v1/admin/connectors/{slug}/availability` | `super_admin` | Não | Não | Não |
| Pendente | `getPlatformAdminDetails` | `GET` | `/api/v1/admin/details` | `super_admin` | Não | Não | Não |
| Pendente | `createOrganization` | `POST` | `/api/v1/admin/organizations` | `super_admin` | Não | Sim | Não |
| Pendente | `updateOrganizationAdmin` | `PATCH` | `/api/v1/admin/organizations/{orgId}` | `super_admin` | Não | Não | Não |
| Pendente | `updateOrganizationEntitlements` | `PUT` | `/api/v1/admin/organizations/{orgId}/entitlements` | `super_admin` | Não | Não | Não |
| Pendente | `deleteOrganization` | `DELETE` | `/api/v1/admin/organizations/{organizationId}` | `super_admin` | Não | Não | Não |
| Pendente | `getPlatformOverview` | `GET` | `/api/v1/admin/overview` | `super_admin` | Não | Não | Não |
| Pendente | `listGlobalSupportTickets` | `GET` | `/api/v1/admin/support-tickets` | `super_admin` | Não | Não | Não |
| Pendente | `resolveSupportTicket` | `PATCH` | `/api/v1/admin/support-tickets/{ticketId}` | `super_admin` | Não | Não | Não |
| Pendente | `listMcpDomainRules` | `GET` | `/api/v1/admin/mcp-domains` | `super_admin` | Não | Não | Não |
| Pendente | `upsertMcpDomainRule` | `POST` | `/api/v1/admin/mcp-domains` | `super_admin` | Não | Não | Não |
| Pendente | `deleteMcpDomainRule` | `DELETE` | `/api/v1/admin/mcp-domains/{id}` | `super_admin` | Não | Não | Não |
| Pendente | `createMcpConnection` | `POST` | `/api/v1/mcp/connections` | `integrations.manage` | Sim | Sim | Não |
| Pendente | `deleteMcpServer` | `DELETE` | `/api/v1/mcp/connections/{connectionId}` | `integrations.manage` | Sim | Não | Não |
| Pendente | `checkMcpServerChanges` | `POST` | `/api/v1/mcp/connections/{connectionId}/check-changes` | `integrations.manage` | Sim | Não | Não |
| Pendente | `updateMcpToolPolicies` | `PUT` | `/api/v1/mcp/connections/{connectionId}/policies` | `integrations.manage` | Sim | Não | Não |
| Pendente | `approveMcpToolChange` | `POST` | `/api/v1/mcp/connections/{connectionId}/tools/{toolKey}/approve-change` | `integrations.manage` | Sim | Sim | Não |
| Pendente | `discoverMcpServer` | `POST` | `/api/v1/mcp/discover` | `integrations.manage` | Sim | Não | Não |
