---
name: arm-develop-docs
description: Produzir documentos corporativos da ARM Develop — PRDs, propostas, NDAs e minutas de contratos — seguindo o padrão editorial da referência visual canônica, com logo oficial e diagramação A4 vertical.
---

# ARM Develop — Documentos corporativos v1.3

**Versão:** 1.3.0

Esta skill apoia a produção de documentos corporativos da ARM Develop. O identificador anterior `arm-develop-prd` foi renomeado para `arm-develop-docs`; pedidos e prompts antigos com o nome anterior devem ser atendidos por esta skill.

## Regra principal (não negociável)
A referência VISUAL CANÔNICA é `assets/ARM_PRD_Licitacoes_Editorial_REFERENCIA.pdf` (28 páginas). **Não usar a amostra antiga de 3 páginas nem a skill v1.1 como matriz visual.** Não basta usar cores parecidas: reproduzir a gramática de layout observada no PDF, adaptando o conteúdo de cada projeto. Conferir capa, páginas textuais, tabelas, diagramas e rodapés diretamente no PDF.

## Identidade e marca
- Marca gráfica oficial: `assets/arm-logo-circular-oficial.png`, exatamente como fornecida pelo usuário; não redesenhar nem substituir por outro símbolo.
- No PDF de referência, capa com fundo grafite quase preto, logotipo circular pequeno no topo esquerdo, lettering ARM em branco e DEVELOP em tamanho reduzido; linha horizontal fina; título principal grande branco em duas ou mais linhas, etiqueta PRODUCT REQUIREMENTS DOCUMENT, filete horizontal curto azul-cinza, subtítulo e metadados inferiores.
- Miolo branco: logotipo circular preto à esquerda do ARM, DEVELOP menor, linha superior grafite, micro-rótulos cinza, títulos grafite, rodapé com identificação institucional e paginação. Usar a logo em tamanho pequeno e proporcional; nunca ampliar o círculo até virar elemento decorativo.
- Paleta orientadora extraída visualmente: grafite #202326; branco #FFFFFF; cinza de apoio #F2F4F4; cinza médio #6A7075; acento discreto #B7C7CA. Valores aproximados: o PDF de referência é a autoridade visual.
- Formato A4 vertical. Referência observada: margens de cerca de 46 pt, hierarquia com títulos de capa grandes e títulos internos ~25 pt, texto de leitura confortável. Preservar espaçamento editorial sem criar páginas quase vazias artificialmente.

## Componentes editoriais obrigatórios
1. Capa: reproduzir composição do PDF de referência, trocando apenas produto, subtítulo, versão, escopo e data.
2. Cabeçalho do miolo: marca circular + ARM DEVELOP + filete fino; etiquetas de seção; hierarquia coerente.
3. Requisitos: tabelas com ID, descrição verificável, prioridade, regras associadas e critérios de aceite; cabeçalho escuro e alternância suave quando presente na referência.
4. Arquitetura: diagramas reais de blocos, limites e fluxos, com conectores legíveis; explicitar fontes, ingestão, normalização, catálogo, API, dashboard e alertas conforme o produto. Não substituir diagramas por listas.
5. Rodapé: ARM DEVELOP / PRODUCT ENGINEERING à esquerda, tipo do documento + página/total à direita; traço fino acima.
6. Seções longas: quebrar naturalmente, evitando títulos órfãos, tabelas cortadas, páginas com grandes vazios sem intenção e fontes pequenas.

## Conteúdo do PRD
Aplicar `references/prd-structure.md`. Incluir problema, usuários, escopo e exclusões, jornadas, RFs, regras de negócio, integrações, modelo de dados, APIs, RNFs, arquitetura, segurança, LGPD, observabilidade, métricas, critérios de aceite, roadmap, riscos e decisões abertas. IDs estáveis RF-001, RN-001, RNF-001, INT-001. Marcar hipóteses e dependências A VALIDAR. Não inventar homologações, cobertura, preços, SLAs ou garantias.

## Processo de execução
1. Ler o briefing e as referências. Confirmar fontes e distinguir fato de recomendação.
2. **Abrir e renderizar o PDF canônico**: inspecionar capa, página textual, tabela de requisitos e arquitetura antes de gerar o documento.
3. Criar conteúdo completo e mapa de seções. Usar linguagem profissional, concisa, sem clichês de IA.
4. Gerar PDF A4 com ReportLab ou ferramenta de diagramação que consiga reproduzir fielmente o layout. Não depender de estilos default de DOCX para definir o PDF.
5. Renderizar todas as páginas; comparar amostras com o PDF canônico. Corrigir cortes, vazios, contraste, tabelas e logo.
6. Se solicitado DOCX, gerar uma versão editável coerente com a mesma identidade e conteúdo; não afirmar pixel-perfect quando não for.
7. Informar versão e decisões pendentes; nunca afirmar que a skill foi instalada permanentemente se apenas o ZIP foi criado.

## Reprovação automática
- Capa branca ou genérica; logo ausente, trocada ou esticada.
- Uso do modelo anterior de três páginas como referência primária.
- Diagramas ausentes, tabelas ilegíveis, excesso de caixas coloridas, emojis, slogans de marketing.
- PRD sem critérios de aceite, sem erros/estados de integrações ou com alegações não verificadas.
- PDF não inspecionado visualmente após exportação.

## Roteamento de documentos corporativos
Além de PRD, suportar: NDA bilateral/unilateral; contrato de prestação de serviços de tecnologia; proposta técnica/comercial; contrato privado B2B; minuta para contratação com ente público; instrumento de parceria público-privada (PPP) **somente como estrutura preliminar sujeita a assessoria jurídica especializada**. Consultar `references/legal-document-rules.md` e selecionar `templates/legal/` conforme o instrumento. Não confundir contratação pública regida pela Lei 14.133/2021 com PPP regida pela Lei 11.079/2004. A proposta comercial não substitui contrato. Nunca alegar validade jurídica automática.

## Design para documentos jurídicos e comerciais
Aplicar o MESMO PDF canônico e logo circular da v1.2; preservar capa grafite, miolo branco, hierarquia, cabeçalho, rodapé e paginação. Para contratos, privilegiar numeração hierárquica de cláusulas, texto corrido legível, quadros-resumo discretos, tabelas de anexos e campos de assinatura. Sem cards decorativos, emojis, frases genéricas, ou cláusulas inventadas como obrigações aprovadas. Modelos com [CAMPOS A PREENCHER] e cláusulas opcionais claramente identificadas.

## Comando
`Use a skill arm-develop-docs v1.3 e os arquivos de referência em assets/references/templates para criar [PRD, proposta, NDA ou contrato] de [produto/projeto], A4 vertical, seguindo a identidade visual ARM. Para PRD, inclua requisitos verificáveis, arquitetura, diagramas e critérios de aceite. Entregue PDF e, se solicitado, DOCX.`
