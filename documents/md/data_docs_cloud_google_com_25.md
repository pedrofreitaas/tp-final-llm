# Projetar uma estratégia de armazenamento ideal para sua carga de trabalho na nuvem

Este guia ajuda você a avaliar os requisitos de armazenamento da sua carga de trabalho na nuvem, entender as opções de armazenamento disponíveis no Google Cloude criar uma estratégia de armazenamento que forneça o valor comercial ideal.

Para acessar um resumo visual das principais recomendações de design, consulte o [diagrama da árvore de decisão](#decision_tree) .

Para informações sobre como selecionar serviços de armazenamento para cargas de trabalho de IA e ML, consulte [Projetar armazenamento para cargas de trabalho de IA e ML em Google Cloud](https://docs.cloud.google.com/architecture/ai-ml/storage-for-ai-ml?hl=pt-br) .

## Informações gerais do processo de design

Como arquiteto de nuvem, ao planejar o armazenamento para uma carga de trabalho na nuvem, primeiro considere as características funcionais da carga de trabalho, as restrições de segurança, os requisitos de resiliência, as expectativas de desempenho e as metas de custo. Em seguida, revise os serviços e recursos de armazenamento disponíveis emGoogle Cloud. Em seguida, com base nos seus requisitos e nas opções disponíveis, você seleciona os serviços e recursos de armazenamento necessários. O diagrama a seguir mostra esse processo de design de três fases:

Abordagem em fases para projetar armazenamento para cargas de trabalho na nuvem.

<!-- image -->

**Observação** : o processo de design pode ser iterativo. Ao analisar ou selecionar opções de armazenamento, você pode descobrir recursos que podem melhorar o comportamento do aplicativo e decidir ajustar seus requisitos para aproveitar esses recursos.

## Definir seus requisitos

Use os questionários nesta seção para definir os principais requisitos de armazenamento da carga de trabalho que você quer implantar no Google Cloud.

### Diretrizes para definir requisitos de armazenamento

Ao responder aos questionários, considere as seguintes diretrizes:

- **Definir requisitos de forma granular** Por exemplo, se o aplicativo precisar de armazenamento de arquivos baseado no Network File System (NFS), identifique a versão necessária do NFS.
- **Considerar requisitos futuros** Por exemplo, sua implantação atual pode atender a usuários em países da Ásia, mas é possível que você queira expandir os negócios para outros continentes. Nesse caso, considere todos os requisitos regulamentares relacionados ao armazenamento dos novos territórios de negócios.
- **Considerar oportunidades e requisitos específicos da nuvem**
    - Aproveite as oportunidades específicas da nuvem. Por exemplo, para otimizar o custo de armazenamento dos dados armazenados no Cloud Storage, você pode controlar a duração do armazenamento usando políticas de retenção de dados e configurações do ciclo de vida.
    - Considere os requisitos específicos da nuvem. Por exemplo, os dados locais podem existir em um único data center, e talvez seja necessário replicar os dados migrados em dois locais doGoogle Cloud para redundância.

### Questionários

Os questionários a seguir não são listas de verificação completas para o planejamento. Use-os como ponto de partida para analisar sistematicamente todos os requisitos de armazenamento da carga de trabalho que você quer implantar no Google Cloud.

#### Avaliar as características da sua carga de trabalho

- Que tipo de dados você precisa armazenar? **Exemplos**
- De quanto capacidade você precisa? Considere seus requisitos atuais e futuros.
- A capacidade deve ser escalonada automaticamente com o uso?
- Quais são os requisitos de acesso? Por exemplo, os dados precisam ser acessíveis de fora do Google Cloud?
- Quais são os padrões esperados de leitura e gravação? **Exemplos**
- A carga de trabalho precisa de acesso baseado em arquivo, como NFS?
- Vários clientes podem ler ou gravar dados simultaneamente?

#### Identificar restrições de segurança

- Quais são seus requisitos de criptografia de dados? Por exemplo, você precisa usar chaves controladas por você?
- Há algum requisito de residência para os dados?

#### Definir requisitos de resiliência de dados

- Sua carga de trabalho precisa de cache de baixa latência ou espaço temporário?
- Você precisa replicar os dados na nuvem para redundância?
- Você precisa de uma consistência rigorosa de leitura e gravação para conjuntos de dados replicados?

#### Definir expectativas de desempenho

- Qual é a taxa de E/S necessária?
- De quais níveis de capacidade de leitura e gravação seu aplicativo precisa?
- Para quais ambientes você precisa de armazenamento? Para uma determinada carga de trabalho, você pode precisar de armazenamento de alto desempenho para o ambiente de produção, mas pode escolher uma opção de menor desempenho para os ambientes de não produção.

## Revise as opções de armazenamento

OGoogle Cloud oferece serviços de armazenamento para todos os principais formatos: bloco, arquivo e objeto. Revise e avalie os recursos, as opções de design e as vantagens relativas dos serviços disponíveis para cada formato de armazenamento.

### Visão geral

#### Armazenamento em blocos

Os dados que você armazena no armazenamento em blocos são divididos em blocos, cada um armazenado como um *bloco* separado com um endereço exclusivo. Os aplicativos acessam dados fazendo referência aos endereços de bloco apropriados. O armazenamento em blocos é otimizado para cargas de trabalho com IOPS alto, como o processamento de transações. É semelhante à rede de área de armazenamento (SAN) local e aos sistemas de armazenamento conectado diretamente (DAS).

As opções de armazenamento em blocos no Google Cloud fazem parte do serviço do Compute Engine.

| Opção                  | Informações gerais                                                                                                                                                                                                 |
|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Persistent Disk        | Unidades de disco rígido dedicadas (HDD) e unidades de estado sólido (SSD) para aplicativos empresariais e de banco de dados implantados em VMs do Compute Engine e em clusters do Google Kubernetes Engine (GKE). |
| Google Cloud Hyperdisk | Armazenamento em rede rápido e redundante para VMs do Compute Engine  e clusters do GKE, com desempenho configurável e  volumes que podem ser redimensionados dinamicamente.                                       |
| SSD local              | Armazenamento em blocos temporário, anexado localmente, para aplicativos de alto desempenho.                                                                                                                       |

#### Armazenamento de arquivos

Os dados são organizados e representados em uma hierarquia de *arquivos* armazenados em pastas, semelhante ao armazenamento conectado à rede local (NAS). Os sistemas de arquivos podem ser ativados em clientes usando protocolos como NFS e Server Message Block (SMB). Os aplicativos acessam dados usando o nome de arquivo e o caminho de diretório relevantes.

OGoogle Cloud oferece uma variedade de soluções totalmente gerenciadas e de terceiros para armazenamento de arquivos.

| Solução                     | Visão geral                                                                                                                                                                                                                                                                                          |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Filestore                   | Armazenamento baseado em arquivo usando servidores de arquivos NFS para VMs do Compute Engine e clusters do Google Kubernetes Engine.  Escolha um  [nível de serviço](https://docs.cloud.google.com/filestore/docs/service-tiers?hl=pt-br)  (básico, zonal ou regional) adequado ao seu caso de uso. |
| Google Cloud Managed Lustre | Sistema de arquivos paralelo de baixa latência para IA, computação de alto desempenho (HPC) e aplicativos com uso intenso de dados.                                                                                                                                                                  |
| NetApp Volumes              | Armazenamento baseado em arquivo usando NFS ou SMB.  Escolha um nível de serviço (Flex, Standard, Premium ou Extreme) adequado ao seu caso de uso.                                                                                                                                                   |
| Mais opções                 | [Resumo das opções de servidor de arquivos](https://docs.cloud.google.com/architecture/filers-on-compute-engine?hl=pt-br#summary_of_file-server_solutions)  Consulte .                                                                                                                               |

#### Armazenamento de objetos

Os dados são armazenados como *objetos* em uma hierarquia plana de *buckets* .

Cada objeto recebe um ID exclusivo globalmente. Os objetos podem ter metadados atribuídos pelo sistema e definidos pelo usuário para ajudar a organizar e gerenciar os dados. Os aplicativos acessam dados fazendo referência aos IDs de objeto, usando APIs REST ou bibliotecas de cliente.

O Cloud Storage fornece armazenamento de objetos de baixo custo, altamente durável e ilimitado para diversos tipos de dados. Os dados que você armazena no Cloud Storage podem ser acessados de qualquer lugar, dentro e fora do Google Cloud. A redundância opcional entre regiões oferece confiabilidade máxima. Selecione uma *classe* de armazenamento que atenda aos seus requisitos de retenção de dados e frequência de acesso.

### Análise comparativa

A tabela a seguir lista os principais recursos dos serviços de armazenamento emGoogle Cloud.

|                                                           | Persistent Disk                                                                                                                                                                                                                                                                                                                                          | Hiperdisco                                                                                                                                                                                                                               | SSD local                                                                                                                                                                                           | Filestore                                                                                                                                                                                                                                                                                                                      | Managed Lustre                                                                                                                                                                           | NetApp Volumes                                                                                                                                                                                                                                                                                                                                                                                                     | Cloud Storage                                                                                                                                                                                                                                        |
|-----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Capacidade**  fullscreen                                | 10 GiB a 64 TiB por disco  Até 257 TiB por VM                                                                                                                                                                                                                                                                                                            | De 4 GiB a 64 TiB por disco  Até 512 TiB por VM  10 TiB a 1 PiB por pool de armazenamento                                                                                                                                                | 375 GiB por disco  Até 12 TiB por VM  O  [SSD Titanium](https://docs.cloud.google.com/compute/docs/disks/local-ssd?hl=pt-br#titanium-ssd-perf-nvme)  é uma opção de SSD local com maior capacidade. | 1 a 100 TiB por instância                                                                                                                                                                                                                                                                                                      | De 18 TiB a 8 PiB                                                                                                                                                                        | De 1 TiB a 10 PiB por pool de armazenamento  1 GiB a 1 PiB por volume                                                                                                                                                                                                                                                                                                                                              | Não há limite inferior ou superior                                                                                                                                                                                                                   |
| **Escalonamento**  aspect\_ratio                          | - Escalonar verticalmente - Adicionar e remover discos - [Escalonamento automático](https://docs.cloud.google.com/compute/docs/instance-groups?hl=pt-br#managed_instance_groups)                                                                                                                                                                         | Escalonar verticalmente                                                                                                                                                                                                                  | Não escalonável                                                                                                                                                                                     | - Básico: escalonar verticalmente - Zonal e regional: escalonar verticalmente vertical                                                                                                                                                                                                                                         | Escalonável                                                                                                                                                                              | Aumentar ou diminuir a escala                                                                                                                                                                                                                                                                                                                                                                                      | Escala automaticamente com base no uso                                                                                                                                                                                                               |
| **Compartilhamento**  share                               | Compatível                                                                                                                                                                                                                                                                                                                                               | Compatível                                                                                                                                                                                                                               | Não compartilhável                                                                                                                                                                                  | Montável em várias VMs do Compute Engine, clientes remotos e clusters do GKE                                                                                                                                                                                                                                                   | Montável em várias VMs do Compute Engine e clusters do GKE.                                                                                                                              | Montável em várias VMs do Compute Engine e clusters do GKE                                                                                                                                                                                                                                                                                                                                                         | - Leitura/gravação de qualquer lugar - Integração com o [Cloud CDN](https://docs.cloud.google.com/cdn/docs/overview?hl=pt-br) e CDNs de terceiros                                                                                                    |
| **Opções de chave de criptografia**  enhanced\_encryption | - Google-owned and Google-managed encryption keys - Gerenciada pelo cliente - Fornecidas pelo cliente                                                                                                                                                                                                                                                    | - Google-owned and Google-managed encryption keys - Gerenciada pelo cliente - Fornecidas pelo cliente                                                                                                                                    | Google-owned and Google-managed encryption keys                                                                                                                                                     | - Google-owned and Google-managed encryption keys - Gerenciadas pelo cliente (níveis zonal e regional)                                                                                                                                                                                                                         | Google-owned and Google-managed encryption keys                                                                                                                                          | - Google-owned and Google-managed encryption keys - Gerenciada pelo cliente                                                                                                                                                                                                                                                                                                                                        | - Google-owned and Google-managed encryption keys - Gerenciada pelo cliente - Fornecidas pelo cliente                                                                                                                                                |
| **Persistência**  save                                    | Duração do disco                                                                                                                                                                                                                                                                                                                                         | Duração do disco                                                                                                                                                                                                                         | Temporário (os dados são perdidos quando a VM é interrompida ou excluída)                                                                                                                           | Ciclo de vida da instância do Filestore                                                                                                                                                                                                                                                                                        | Ciclo de vida da instância do Managed Lustre                                                                                                                                             | Duração do volume                                                                                                                                                                                                                                                                                                                                                                                                  | Vida útil do bucket                                                                                                                                                                                                                                  |
| **Disponibilidade**  content\_copy                        | - Zonal - [Replicação entre zonas](https://docs.cloud.google.com/compute/docs/disks/about-regional-persistent-disk?hl=pt-br) - [Snapshots](https://docs.cloud.google.com/compute/docs/disks/snapshots?hl=pt-br) (manuais ou programados) - [Clonagem de discos](https://docs.cloud.google.com/compute/docs/disks/create-disk-from-source?hl=pt-br#clone) | Zonal  [Clonagem de discos](https://docs.cloud.google.com/compute/docs/disks/create-disk-from-source?hl=pt-br#clone)  [Replicação entre zonas](https://docs.cloud.google.com/compute/docs/disks/about-regional-persistent-disk?hl=pt-br) | Zonal                                                                                                                                                                                               | - Regional ou por zona com base no nível - [Snapshots](https://docs.cloud.google.com/filestore/docs/snapshots?hl=pt-br) para níveis regionais e por zona - [Backups](https://docs.cloud.google.com/filestore/docs/backups?hl=pt-br) - [Replicação](https://docs.cloud.google.com/filestore/docs/instance-replication?hl=pt-br) | Zonal                                                                                                                                                                                    | - Regional (Flexível) ou por zona (todos os níveis) - [Backups](https://docs.cloud.google.com/netapp/volumes/docs/protect-data/about-volume-backups?hl=pt-br) - [Snapshots](https://docs.cloud.google.com/netapp/volumes/docs/configure-and-use/volume-snapshots/overview?hl=pt-br) - [Replicação entre regiões](https://docs.cloud.google.com/netapp/volumes/docs/protect-data/about-volume-replication?hl=pt-br) | - Dados redundantes entre zonas - Opções de [redundância entre regiões](https://docs.cloud.google.com/storage/docs/availability-durability?hl=pt-br#cross-region-redundancy)                                                                         |
| **Desempenho**  speed                                     | [Escalonamento linear](https://docs.cloud.google.com/compute/docs/disks/performance?hl=pt-br)  com tamanho do disco e contagem de CPU                                                                                                                                                                                                                    | [escalonamento dinâmico](https://docs.cloud.google.com/compute/docs/disks/optimize-hyperdisk?hl=pt-br)  Armazenamento permanente com                                                                                                     | [com alto desempenho](https://docs.cloud.google.com/compute/docs/disks/local-ssd?hl=pt-br#performance)  Armazenamento de rascunho                                                                   | - Básico: [desempenho consistente](https://docs.cloud.google.com/filestore/docs/performance?hl=pt-br) - Zonal e regional: [escalonamento dinâmico](https://docs.cloud.google.com/filestore/docs/custom-performance?hl=pt-br)                                                                                                   | [Escalonamento linear com capacidade provisionada](https://docs.cloud.google.com/managed-lustre/docs/create-instance?hl=pt-br#performance-tiers)  e várias opções de nível de desempenho | Desempenho escalonável  As expectativas dependem do  [nível de serviço](https://docs.cloud.google.com/netapp/volumes/docs/performance/expected-performance?hl=pt-br)                                                                                                                                                                                                                                               | [Taxas de leitura e gravação de escalonamento automático e redistribuição dinâmica de carga](https://docs.cloud.google.com/storage/docs/request-rate?hl=pt-br)  [Anywhere Cache](https://docs.cloud.google.com/storage/docs/anywhere-cache?hl=pt-br) |
| **Gerenciamento**  construction                           | Formatar e ativar manualmente                                                                                                                                                                                                                                                                                                                            | Formatar e ativar manualmente                                                                                                                                                                                                            | Formate, liste e monte manualmente                                                                                                                                                                  | Totalmente gerenciado                                                                                                                                                                                                                                                                                                          | Totalmente gerenciado                                                                                                                                                                    | Totalmente gerenciado                                                                                                                                                                                                                                                                                                                                                                                              | Totalmente gerenciado                                                                                                                                                                                                                                |

**Observação** : para comparar os custos das opções de armazenamento, use a [calculadora de preços doGoogle Cloud](https://cloud.google.com/products/calculator?hl=pt-br) .

A tabela a seguir lista os tipos de carga de trabalho para os quais cada opção de armazenamento do Google Cloudé adequada:

| Opção de armazenamento   | Tipos de carga de trabalho                                                                                                                                                                             |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Persistent Disk          | - Aplicativos com uso intenso de IOPS ou sensíveis à latência - Bancos de dados - Armazenamento somente leitura compartilhado - Backups de VM rápidos e duráveis                                       |
| Hyperdisk                | - Aplicativos com uso intenso de IOPS ou sensíveis à latência - Bancos de dados - Armazenamento somente leitura compartilhado - Backups de VM rápidos e duráveis - Análise de escalonamento horizontal |
| SSD local                | - Bancos de dados otimizados para Flash - Armazenamento em cache para análise - Disco de trabalho                                                                                                      |
| Filestore                | - Sistemas de arquivos lift-and-shift no local - Arquivos de configuração compartilhados - Ferramentas e utilitários comuns - Registros centralizados                                                  |
| Managed Lustre           | - Cargas de trabalho de IA e ML - HPC                                                                                                                                                                  |
| NetApp Volumes           | - Sistemas de arquivos lift-and-shift no local - Arquivos de configuração compartilhados - Ferramentas e utilitários comuns - Registros centralizados - Cargas de trabalho do Windows                  |
| Cloud Storage            | - Streaming de vídeos - Bibliotecas de recursos de mídia - Data lakes de alta capacidade - Backups e arquivos - Conteúdo de cauda longa                                                                |

## Escolher uma opção de armazenamento

A seleção de uma estratégia de armazenamento tem duas partes:

- Decidir quais serviços de armazenamento você precisa.
- Escolha dos recursos e opções de design necessários em um determinado serviço. Exemplos de recursos específicos do serviço e opções de design Persistent Disk Hiperdisco Filestore NetApp Volumes Cloud Storage

### Recomendações de armazenamento

Use as recomendações a seguir como ponto de partida para escolher os serviços de

armazenamento e recursos que atendem aos seus requisitos. Para orientações específicas sobre cargas de trabalho de IA e ML, consulte

[Planejar armazenamento para cargas de trabalho de IA e ML em Google Cloud](https://docs.cloud.google.com/architecture/ai-ml/storage-for-ai-ml?hl=pt-br) .

As recomendações gerais de armazenamento também são apresentadas como uma [árvore de decisão](#decision_tree) mais adiante neste documento.

**Observação** : as recomendações neste documento são baseadas em diferenciais importantes de cada serviço, como a escala ilimitada do Cloud Storage. Mas, conforme mostrado na [análise comparativa](#comparative_analysis) , todos os serviços de armazenamento no Google Cloud oferecem desempenho, confiabilidade, flexibilidade e segurança de nível empresarial comparáveis. Ao escolher os serviços de armazenamento necessários, considere os requisitos específicos, as metas de custo e os recursos detalhados de cada serviço.

- Para aplicativos que precisam de um *sistema de arquivos paralelo* , use o Lustre gerenciado.
- Para aplicativos que precisam de *acesso baseado em arquivos* , escolha um serviço de armazenamento de arquivos adequado com base nos seus requisitos de protocolo de acesso, disponibilidade e desempenho. Protocolo de acesso Recomendação NFS Para mais informações sobre as diferenças entre os níveis de serviço do Filestore, consulte [Níveis de serviço](https://docs.cloud.google.com/filestore/docs/service-tiers?hl=pt-br) . SMB Use o NetApp Volumes.
- Para cargas de trabalho que precisam de armazenamento principal com *alto desempenho* , use hiperdisco, SSD local ou Persistent Disk, dependendo dos seus requisitos. Requisito Recomendação Cache ou disco de trabalho rápido Use discos SSD locais (temporários). Armazenamento em blocos com desempenho e capacidade escalonáveis de forma independente Use o Hyperdisk. Escolha um tipo de disco adequado com base nos seus requisitos: Para mais informações, consulte [Sobre o Google Cloud Hyperdisk](https://docs.cloud.google.com/compute/docs/disks/hyperdisks?hl=pt-br) . Armazenamento em blocos com capacidade escalonável Use o Persistent Disk. Escolha um tipo de disco adequado com base nos seus requisitos: Para mais informações, consulte [Sobre o Persistent Disk](https://docs.cloud.google.com/compute/docs/disks/persistent-disks?hl=pt-br) .
    - Dependendo dos requisitos de redundância, escolha entre discos regionais e zonais. Requisito Recomendação Redundância em uma única zona em uma região Use o Hyperdisk ou o Persistent Disk zonal. Redundância em várias zonas dentro de uma região Use o Hyperdisk High Availability ou o Persistent Disk regional.
- Para armazenamento *ilimitado e disponível globalmente* , use o Cloud Storage. Dependendo da frequência de acesso a dados e da duração do armazenamento, escolha uma classe adequada do Cloud Storage. Requisito Recomendação&gt; A frequência de acesso varia ou o período de armazenamento de dados é desconhecido ou não previsível. Use o recurso [Autoclass](https://docs.cloud.google.com/storage/docs/autoclass?hl=pt-br) para fazer a transição automática de objetos em um bucket para classes de armazenamento apropriadas com base no padrão de acesso de cada objeto. Armazenamento para dados que são acessados com frequência, incluindo para análise de alta capacidade, data lakes, sites, streaming de vídeos e aplicativos para dispositivos móveis. Use a classe de armazenamento [Standard](https://docs.cloud.google.com/storage/docs/storage-classes?hl=pt-br#standard) . Para armazenar em cache os dados acessados com frequência e exibi-los em locais próximos aos clientes, use o [Cloud CDN](https://docs.cloud.google.com/cdn/docs/setting-up-cdn-with-bucket?hl=pt-br) . Para cargas de trabalho com uso intenso de leitura, mudanças de dados pouco frequentes e leituras frequentes (como treinamento, inferência e análise de ML), é possível melhorar o desempenho de leitura e reduzir os custos de transferência de dados usando o [cache em qualquer lugar](https://docs.cloud.google.com/storage/docs/anywhere-cache?hl=pt-br) . Armazenamento de baixo custo para dados acessados com pouca frequência que podem ser armazenados por pelo menos 30 dias (por exemplo, backups e conteúdo multimídia extenso). Use a classe de armazenamento [Nearline](https://docs.cloud.google.com/storage/docs/storage-classes?hl=pt-br#nearline) . Armazenamento de baixo custo para dados acessados com pouca frequência que podem ser armazenados por pelo menos 90 dias (por exemplo, recuperação de desastres). Use a classe de armazenamento [Coldline](https://docs.cloud.google.com/storage/docs/storage-classes?hl=pt-br#coldline) . Armazenamento de menor custo para dados acessados com pouca frequência que podem ser armazenados por pelo menos 365 dias, incluindo arquivos regulatórios. Use a classe de armazenamento [Archive](https://docs.cloud.google.com/storage/docs/storage-classes?hl=pt-br#archive) . Para uma análise comparativa detalhada, consulte [Classes do Cloud Storage](https://docs.cloud.google.com/storage/docs/storage-classes?hl=pt-br) .

### Opções de transferência de dados

Depois de escolher os serviços de armazenamento Google Cloud adequados, para implantar e

executar cargas de trabalho, é preciso transferir seus dados para o Google Cloud. Os dados que precisam ser transferidos podem existir no local ou em outras plataformas de nuvem.

É possível usar os seguintes métodos para transferir dados para o Google Cloud:

- Transferir dados online usando o [Serviço de transferência do Cloud Storage](https://docs.cloud.google.com/storage/transfer?hl=pt-br) : automatize a transferência de grandes quantidades de dados entre sistemas de armazenamento de objetos e arquivos, incluindo o Cloud Storage, Amazon S3, serviços de armazenamento do Azure e fontes de dados no local.
- Transfira dados off-line usando o [Transfer Appliance](https://docs.cloud.google.com/transfer-appliance?hl=pt-br) : transfira e carregue grandes quantidades de dados off-line para Google Cloud em situações quando a conectividade de rede e a largura de banda são limitadas, caras ou estão indisponíveis.
- Fazer upload de dados para o Cloud Storage: faça upload de dados on-line para buckets do Cloud Storage usando o console Google Cloud , CLI gcloud, as APIs Cloud Storage ou as bibliotecas de cliente.

Ao escolher um método de transferência de dados, considere fatores como tamanho dos dados, restrições de tempo, disponibilidade de largura de banda, metas de custo e requisitos de segurança e conformidade. Para saber como planejar e implementar transferências de dados para o Google Cloud, consulte [Migrar para o Google Cloud: transferir grandes conjuntos de dados](https://cloud.google.com/architecture/migration-to-google-cloud-transferring-your-large-datasets?hl=pt-br) .

### Árvore de decisão sobre opções de armazenamento

O diagrama da árvore de decisão a seguir orienta você pelas recomendações de armazenamento do Google Cloud

discutidas anteriormente. Para orientações específicas sobre cargas de trabalho de IA e ML, consulte

[Planejar armazenamento para cargas de trabalho de IA e ML em Google Cloud](https://docs.cloud.google.com/architecture/ai-ml/storage-for-ai-ml?hl=pt-br) .

[Ver uma imagem maior](https://docs.cloud.google.com/static/architecture/images/storage-advisor.svg?hl=pt-br)

Árvore de decisão para selecionar uma estratégia de armazenamento.

<!-- image -->

## A seguir

- Faça uma estimativa do custo de armazenamento usando a [calculadora de preços doGoogle Cloud](https://cloud.google.com/products/calculator?hl=pt-br) .
- Saiba mais sobre as [práticas recomendadas](https://docs.cloud.google.com/architecture/framework?hl=pt-br) para criar uma topologia de nuvem otimizada para segurança, resiliência, custo e desempenho.
- Saiba quando usar [sistemas de arquivos paralelos, como o Lustre, para cargas de trabalho de HPC](https://docs.cloud.google.com/architecture/parallel-file-systems-for-hpc?hl=pt-br) .

## Colaboradores

Autor: [Kumar Dhanagopal](https://www.linkedin.com/in/kumardhanagopal) | Desenvolvedor de soluções de vários produtos

Outros colaboradores:

- [Brennan Doyle](https://www.linkedin.com/in/brennan-doyle-3852641) | Arquiteto de soluções
- [Dean Hildebrand](https://www.linkedin.com/in/dean) | Diretor técnico, escritório do CTO
- [Geoffrey Noer](https://www.linkedin.com/in/geoffreynoer) | Gerente de produto do grupo
- [Jack Zhou](https://www.linkedin.com/in/jack-zhou-3182a44) | Redator técnico
- [Jonas Wu](https://www.linkedin.com/in/jason-wu-03ba421) | Diretor, gerenciamento de produtos
- [Jeff Allen](https://www.linkedin.com/in/jeff-d-allen) | Arquiteto de soluções
- [Samantha He](https://www.linkedin.com/in/samantha-he-05a98173) | Redatora técnica
- [Sean Derrington](https://www.linkedin.com/in/seanderrington) | Gerente de produtos do grupo, Armazenamento

Envie comentários

Exceto em caso de indicação contrária, o conteúdo desta página é licenciado de acordo com a [Licença de atribuição 4.0 do Creative Commons](https://creativecommons.org/licenses/by/4.0/) , e as amostras de código são licenciadas de acordo com a [Licença Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) . Para mais detalhes, consulte as [políticas do site do Google Developers](https://developers.google.com/site-policies?hl=pt-br) . Java é uma marca registrada da Oracle e/ou afiliadas.

Última atualização 2025-05-09 UTC.

Quer enviar seu feedback?

[[["Fácil de entender","easyToUnderstand","thumb-up"],["Meu problema foi resolvido","solvedMyProblem","thumb-up"],["Outro","otherUp","thumb-up"]],[["Difícil de entender","hardToUnderstand","thumb-down"],["Informações incorretas ou exemplo de código","incorrectInformationOrSampleCode","thumb-down"],["Não contém as informações/amostras de que eu preciso","missingTheInformationSamplesINeed","thumb-down"],["Problema na tradução","translationIssue","thumb-down"],["Outro","otherDown","thumb-down"]],["Última atualização 2025-05-09 UTC."],[],[]]

- Produtos e preços
    - [Veja todos os produtos](https://cloud.google.com/products/)
    - [Preços do Google Cloud](https://cloud.google.com/pricing/)
    - [Google Cloud Marketplace](https://cloud.google.com/marketplace/)
    - [Entre em contato com a equipe de vendas.](https://cloud.google.com/contact/)
- Suporte
    - [Community forums](https://discuss.google.dev/c/google-cloud/14/)
    - [Suporte](https://cloud.google.com/support-hub/)
    - [Notas da versão](https://docs.cloud.google.com/release-notes)
    - [Status do sistema](https://status.cloud.google.com/)
- Recursos
    - [GitHub](https://github.com/googlecloudPlatform/)
    - [Introdução ao Google Cloud](/docs/get-started)
    - [Exemplos de código](/docs/samples)
    - [Centro de arquitetura do Cloud](/architecture)
    - [Treinamento e certificação](https://cloud.google.com/learn/training/)
- Envolver
    - [Blog](https://cloud.google.com/blog/)
    - [Eventos](https://cloud.google.com/events/)
    - [X (Twitter)](https://x.com/googlecloud)
    - [Google Cloud no YouTube](https://www.youtube.com/googlecloud)
    - [Google Cloud Tech no YouTube](https://www.youtube.com/googlecloudplatform)

- [Sobre o Google](https://about.google/intl/pt-br/?hl=pt-br)
- [Privacidade](https://policies.google.com/privacy?hl=pt-BR)
- [Termos do site](https://policies.google.com/terms?hl=pt-br)
- [Termos do Google Cloud](https://cloud.google.com/product-terms?hl=pt-br)
- [Manage cookies](#)
- [Essa é nossa terceira década de ação climática: participe!](https://cloud.google.com/sustainability?hl=pt-br)
- Inscreva-se para receber a newsletter do Google Cloud [Inscrever-se](https://cloud.google.com/newsletter/?hl=pt-br)

- English
- Deutsch
- Español
- Español - América Latina
- Français
- Indonesia
- Italiano
- Português
- Português - Brasil
- 中文 - 简体
- 中文 - 繁體
- 日本語
- 한국어