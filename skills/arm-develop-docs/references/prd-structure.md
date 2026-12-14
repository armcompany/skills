# Estrutura padrão ARM Develop — PRD

## 00. Controle documental
Nome, código, versão, status (Draft / Review / Approved), autor, revisores, data, confidencialidade, histórico de alterações e decisões pendentes.

## 01. Contexto e problema
Problema mensurável, situação atual, usuários, oportunidades e evidências. Separar fatos de hipóteses.

## 02. Objetivos e métricas
Resultados esperados, KPIs, baseline (quando disponível), metas e guardrails. Critérios de sucesso do MVP.

## 03. Escopo
Incluído, excluído, dependências, premissas, fases e restrições.

## 04. Perfis, permissões e jornadas
Personas operacionais (sem ficção desnecessária), papéis, matriz RBAC, jornadas ponta a ponta e casos alternativos.

## 05. Requisitos funcionais
Tabela: ID | capacidade | descrição objetiva | prioridade | regra associada | aceite | fase.

## 06. Regras de negócio
Tabela: ID | condição | decisão/resultado | exceção | rastreabilidade. Tratar duplicidade, vigência, estados, filtros, agendamento e políticas de alertas quando aplicável.

## 07. Dados e integrações
Origem, contrato, cadência, latência, autenticação, licenças, qualidade, transformação, provenance, deduplicação, falhas e reprocessamento.

## 08. Arquitetura
Diagrama de contexto, containers/componentes, fluxo de ingestão, busca, notificação, API e observabilidade. Escolhas e alternativas com ADR resumido.

## 09. Modelo de dados
Entidades, chaves, versionamento, auditoria, retenção, LGPD e ownership.

## 10. API e eventos
Versionamento, recursos, autenticação/autorização, paginação, filtros, rate limiting, webhooks, erros, OpenAPI, exemplos de payload e política de depreciação.

## 11. Requisitos não funcionais
Disponibilidade, desempenho, escalabilidade, recuperação, segurança, isolamento de tenants, acessibilidade, rastreabilidade, custos e suporte. Metas devem ser explicitamente acordadas.

## 12. UX / Dashboard
Mapa de navegação, telas, estados vazios, loading, erros, filtros, ordenação, exportação, notificações e permissões. Wireframes apenas quando ajudam.

## 13. Testes e critérios de aceite
Cenários Given/When/Then, contrato, integração, carga, segurança, recuperação e observabilidade.

## 14. Roadmap e entregáveis
Fases, critérios de entrada/saída, dependências, riscos e definição de pronto.

## 15. Riscos e decisões abertas
Registro com impacto, probabilidade, mitigação, responsável e data de revisão. Decisões marcadas como APROVADA / PROPOSTA / A VALIDAR.

## 16. Referências e anexos
Fontes consultadas com data, glossário, ADRs, exemplos e contratos.

### Adaptação obrigatória por produto
Não preencher seções artificialmente. Fundir seções sem perder rastreabilidade quando o produto for pequeno. Projetos de dados exigem mais atenção à proveniência e atualização; plataformas SaaS exigem multi-tenancy e billing; integrações de mensageria exigem consentimento, políticas do canal e entrega.
