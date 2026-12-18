### 7. Ferramentas de busca

> **Em 30 segundos:** o Google (e outros buscadores) aceita **operadores** que refinam o resultado: aspas para frase exata, sinal de menos para excluir, `site:` para limitar a um site, `filetype:` para um tipo de arquivo, `OR` para "um ou outro". Na prova, a pergunta é "o que este comando faz?".

#### Operadores mais cobrados

| Operador | Exemplo | O que faz |
| --- | --- | --- |
| **"aspas"** | "assistente em administração" | Busca a frase exata, com as palavras juntas e na ordem |
| **-** (menos) | concurso -2024 | Exclui páginas que tenham o termo (sem espaço entre o sinal e a palavra) |
| **site:** | site:ufba.br edital | Busca só dentro daquele site |
| **filetype:** | edital filetype:pdf | Só arquivos daquele formato (pdf, docx, xlsx...) |
| **OR** (ou \|) | UFBA OR UFRB | Resultados com um termo ou outro (precisa estar em maiúsculas) |
| **\*** | "como fazer * de bolo" | Curinga: substitui uma palavra desconhecida |
| **intitle:** | intitle:edital | Termo no título da página |
| **inurl:** | inurl:concurso | Termo no endereço (URL) |
| **..** | notebook 2000..3000 | Intervalo de números |
| **define:** | define:firewall | Mostra definições da palavra (confira: o recurso muda com o tempo) |

- Duas palavras sem operador já são entendidas como **E** (busca as duas). Não precisa escrever AND.
- O Google **não diferencia maiúsculas de minúsculas** (exceto o `OR`, que deve ir em maiúsculas).
- Dá para combinar: `site:gov.br edital filetype:pdf -2023`.

#### Outros recursos

- Busca por imagem (envia uma foto e acha parecidas), por voz e por localização (ex.: "farmácia perto de mim").
- Outros buscadores: Bing, DuckDuckGo. O **Google Acadêmico** busca artigos e trabalhos científicos.
- Resultados patrocinados aparecem marcados como **anúncio**: alguém pagou para aparecer no topo.
- **Cookies e histórico** personalizam resultados. A navegação anônima não grava histórico no computador, mas **não torna você invisível** para o site, a escola, a empresa ou o provedor.

> **Exemplo:** você quer o edital da UFBA em PDF, mas sem resultados antigos de 2019. Digite: `edital UFBA filetype:pdf -2019`.

> **Pegadinha:** `site:` **limita** a busca a um site; não serve para "buscar em todos os sites menos um". Para excluir um site, usa-se `-site:exemplo.com`.

> **Cai em prova:** aspas = frase exata; menos = exclui; `filetype:` = tipo de arquivo; `site:` = dentro de um endereço. Memorize essas quatro.

> **Revisão rápida:**
>
> - Frase exata → aspas.
> - Excluir termo → hífen colado na palavra.
> - Um site específico → `site:`.
> - Formato de arquivo → `filetype:`.
> - Anúncio ≠ resultado "orgânico".

### 8. Computação em nuvem

> **Em 30 segundos:** na nuvem, arquivos e programas ficam em **servidores na internet** (de uma empresa), e você acessa de qualquer aparelho. Há três modelos de serviço: **SaaS** (programa pronto), **PaaS** (plataforma para desenvolver) e **IaaS** (infraestrutura alugada). Sincronizar com a nuvem **não é o mesmo que fazer backup**.

#### Conceito e exemplos

Em vez de guardar tudo no seu computador, você usa recursos "alugados" pela internet. Exemplos de armazenamento: **OneDrive**, **Google Drive**, **Dropbox**, **iCloud**. Exemplos de programas: Gmail, Google Docs, Microsoft 365 (Word, Excel e Outlook online).

#### Características e vantagens

- Acesso de **qualquer lugar e aparelho**, com internet.
- Edição simultânea por várias pessoas e compartilhamento por link ou convite, com permissão de ver, comentar ou editar.
- Pagamento conforme o uso e menor custo com servidores próprios.
- **Escalabilidade (elasticidade):** aumenta ou diminui o espaço contratado rapidamente.
- Cópias redundantes em vários servidores, o que aumenta a disponibilidade.

#### Desvantagens e riscos

- **Depende de internet** (sem conexão, só o que foi baixado ou sincronizado).
- Questões de **privacidade**, de onde os dados ficam e de quem os controla.
- Dependência do fornecedor (se a conta for bloqueada ou o serviço cair, você perde o acesso).
- Link público compartilhado demais pode **expor** o arquivo.

#### Modelos de serviço

| Modelo | O que você recebe | Exemplo |
| --- | --- | --- |
| **SaaS** (Software como Serviço) | Programa pronto, usado pelo navegador | Gmail, Google Docs, Microsoft 365 |
| **PaaS** (Plataforma como Serviço) | Ambiente para desenvolver e publicar aplicações, sem cuidar dos servidores | Google App Engine, Heroku |
| **IaaS** (Infraestrutura como Serviço) | Servidores, rede e armazenamento virtuais alugados; você instala o que quiser | Amazon EC2, máquinas virtuais alugadas |

> **Macete:** do mais "pronto" ao mais "cru": **SaaS** (usa) → **PaaS** (desenvolve) → **IaaS** (monta tudo). Quanto mais perto de IaaS, mais o cliente administra.

#### Modelos de implantação

- **Nuvem pública:** serviços de um provedor oferecidos a muitos clientes pela internet.
- **Nuvem privada:** exclusiva de uma organização (pode ficar no próprio prédio).
- **Nuvem híbrida:** mistura de pública e privada.
- **Nuvem comunitária:** compartilhada por organizações com interesses em comum (ex.: órgãos do governo).

#### Sincronização × backup

**Sincronização** deixa a pasta do computador igual à da nuvem. Se você apagar ou se um vírus criptografar um arquivo, a alteração pode ser replicada para a nuvem. Por isso, sincronizar **não substitui** o backup (veja o item 12). Algumas nuvens têm lixeira e histórico de versões, que ajudam a recuperar arquivos.

> **Pegadinha:** "arquivos na nuvem não precisam de backup, porque estão seguros". Errado: apagar, sobrescrever ou ter a conta invadida também afeta a nuvem.

> **Cai em prova:** a banca descreve uma situação ("o programa pronto, acessado pelo navegador") e pede o modelo (SaaS). E cobra vantagens (acesso de qualquer lugar, compartilhamento) e a dependência de internet.

### 9. Redes de computadores

> **Em 30 segundos:** rede é a ligação entre dispositivos para trocar dados e compartilhar recursos. Aprenda: **tamanho** (PAN, LAN, MAN, WAN), **equipamentos** (roteador, switch, modem, access point) e **protocolos** (regras: TCP/IP, DNS, DHCP, HTTP/HTTPS, FTP, e-mail). A internet é a maior rede do mundo.

#### Classificação por alcance

| Sigla | Nome | Alcance | Exemplo |
| --- | --- | --- | --- |
| **PAN** | Rede pessoal | Poucos metros | Celular com fone Bluetooth |
| **LAN** | Rede local | Casa, sala, prédio | Rede de uma repartição |
| **MAN** | Rede metropolitana | Cidade | Rede de uma prefeitura ou universidade com vários campi na cidade |
| **WAN** | Rede de longa distância | País ou mundo | A internet |

- **Internet:** rede mundial pública.
- **Intranet:** rede **interna** de uma organização, que usa as mesmas tecnologias da internet, mas com acesso restrito aos autorizados (ex.: sistema interno da UFBA).
- **Extranet:** parte da intranet aberta a **parceiros externos** autorizados (fornecedores, clientes).

#### Topologias (formato lógico/físico da rede)

- **Estrela:** todos ligados a um ponto central (switch). A mais comum hoje. Se um cabo falha, só aquele computador cai; se o ponto central falha, a rede inteira cai.
- **Barramento:** todos num mesmo cabo. Rompeu o cabo, a rede para.
- **Anel:** cada máquina liga a duas vizinhas, formando um círculo.
- **Malha (mesh):** muitas conexões entre os nós; muito redundante e confiável (e cara).

#### Equipamentos

| Equipamento | Função |
| --- | --- |
| **Roteador** | Liga redes diferentes (ex.: sua rede à internet) e escolhe o caminho dos dados; o doméstico costuma ter servidor DHCP |
| **Switch** | Liga os computadores dentro da rede local e envia os dados só ao destinatário |
| **Hub** | Repete o sinal para todas as portas; obsoleto e menos seguro |
| **Modem** | Converte o sinal da operadora (telefone, cabo, fibra) em sinal que o computador entende |
| **Access point** | Ponto de acesso Wi-Fi |
| Placa de rede | Interface do computador com a rede (cabo ou Wi-Fi) |

#### Meios de transmissão

- **Cabo de par trançado** (conector RJ-45): o mais comum em redes locais.
- **Fibra óptica:** transmite luz; alta velocidade, longas distâncias, imune a interferência eletromagnética.
- **Cabo coaxial:** TV a cabo e redes antigas.
- **Sem fio:** ondas de rádio (**Wi-Fi**), Bluetooth, redes de celular.

#### Endereços

- **Endereço IP** identifica o dispositivo na rede. **IPv4** tem 32 bits (ex.: 192.168.0.10); **IPv6** tem 128 bits (letras e números hexadecimais, separados por dois-pontos).
- **Endereço MAC:** identificador gravado na placa de rede, em geral fixo.
- **Domínio** (ex.: ufba.br) é o nome fácil de lembrar; o **DNS** o traduz para o IP.
- **URL** é o endereço completo de uma página (ex.: https://www.ufba.br/concursos).

#### Protocolos (as "regras" da conversa)

| Protocolo | Para que serve | Porta |
| --- | --- | --- |
| **TCP/IP** | Conjunto-base da internet. IP endereça e encaminha os pacotes; TCP garante entrega confiável e em ordem | - |
| **UDP** | Entrega rápida, sem garantia (vídeo ao vivo, chamadas) | - |
| **DNS** | Traduz nomes (site.com.br) em endereços IP | 53 |
| **DHCP** | Entrega automaticamente endereço IP e configurações aos dispositivos | 67/68 |
| **HTTP** | Acesso a páginas web, sem criptografia | 80 |
| **HTTPS** | HTTP seguro, com criptografia (TLS/SSL); mostra cadeado no navegador | 443 |
| **FTP** | Transferência de arquivos entre computadores | 21 |
| **SMTP** | Envio de e-mail | 25 (587 no envio pelo cliente) |
| **POP3** | Recebe e, em geral, baixa o e-mail para o computador (normalmente remove do servidor) | 110 |
| **IMAP** | Recebe e mantém no servidor, sincronizado (vários aparelhos veem o mesmo e-mail) | 143 |
| **SSH** | Acesso remoto seguro a outro computador | 22 |

> **Macete:** **S**MTP = **S**aída (envia); **P**OP3 = **P**uxa para o seu computador; **I**MAP = **I**gual em todos os aparelhos.

#### Wi-Fi e segurança

- Wi-Fi é o padrão de rede sem fio.
- Segurança: **WEP** (antiga e quebrada, não use), **WPA**, **WPA2** (muito usada) e **WPA3** (a mais moderna e segura).
- Evite redes abertas (sem senha) para acessar banco ou e-mail; troque a senha padrão do roteador.

> **Pegadinha:** **roteador × switch.** O switch conecta dispositivos de uma mesma rede; o roteador conecta **redes diferentes**. E **DNS × DHCP:** DNS traduz nomes em IP; DHCP **entrega** o IP.

> **Cai em prova:** associar protocolo à função e, às vezes, à porta (80 e 443 web; 25, 110 e 143 e-mail) (DNS = nome→IP; DHCP = IP automático; SMTP envia; POP3/IMAP recebem; HTTPS = seguro); classificar PAN/LAN/MAN/WAN; diferenciar internet, intranet e extranet.

### 10. Segurança da informação

> **Em 30 segundos:** segurança protege a informação com os princípios **CID**: **C**onfidencialidade, **I**ntegridade e **D**isponibilidade; a eles se somam **autenticidade** e **não repúdio**. As ferramentas: senhas fortes, autenticação em dois fatores, **criptografia**, **assinatura digital** e **certificado digital**.

#### Princípios

| Princípio | Significa | Violado quando... |
| --- | --- | --- |
| **Confidencialidade** | Só quem tem autorização acessa | Dados vazam ou são lidos por intruso |
| **Integridade** | A informação está completa e não foi alterada indevidamente | Alguém modifica o conteúdo |
| **Disponibilidade** | Acessível quando necessário | Sistema fora do ar, dados apagados, ataque DDoS |
| **Autenticidade** | Garante quem é o autor/origem | Alguém se passa por outro |
| **Não repúdio** (irretratabilidade) | O autor não pode negar que fez | Alguém nega ter enviado ou assinado |

> **Cai em prova:** o enunciado conta um fato e pergunta que princípio foi violado. Vazou → confidencialidade. Alterado → integridade. Saiu do ar → disponibilidade. Falsificou identidade → autenticidade.

#### Senhas e autenticação

- **Senha forte:** longa (de preferência frase com 12 caracteres ou mais), com letras maiúsculas e minúsculas, números e símbolos; sem datas, nomes ou sequências ("123456"); **diferente em cada serviço**. Gerenciadores de senha ajudam.
- Nunca compartilhe senha nem a anote em local visível.
- **Autenticação em dois fatores (2FA)** combina **dois** fatores de categorias diferentes (**MFA** = dois ou mais):
    - algo que você **sabe** (senha, PIN);
    - algo que você **tem** (celular, token, cartão);
    - algo que você **é** (digital, rosto, íris: biometria).
- Senha + pergunta secreta são **dois itens do mesmo fator** (conhecimento): não formam 2FA de verdade.

#### Criptografia

Transforma a informação em código ilegível para quem não tem a chave.

| | Simétrica | Assimétrica |
| --- | --- | --- |
| **Chaves** | Uma só (a mesma cifra e decifra) | Par: pública e privada |
| **Velocidade** | Rápida | Lenta |
| **Problema** | Como repassar a chave com segurança | Mais lenta; exige gerenciar os pares |
| **Exemplos** | AES (também DES, 3DES) | RSA |

- Na assimétrica, o que uma chave cifra, **só a outra** decifra. A **pública** pode ser divulgada; a **privada** é secreta, só do dono.
- **Sigilo** (confidencialidade): o remetente cifra com a chave **pública do destinatário**; só o destinatário decifra, com a **privada** dele.
- **Hash:** função que gera uma "impressão digital" do arquivo. Não tem volta (não se "descriptografa" um hash). Serve para conferir **integridade**. Exemplos: SHA-256, MD5 (este, ultrapassado).

#### Assinatura digital e certificado digital

- **Assinatura digital:** o autor "assina" (resumo do arquivo cifrado com a **chave privada** dele). Qualquer um confere com a **chave pública**. Garante **autenticidade, integridade e não repúdio**. **Não** garante sigilo.
- **Certificado digital:** documento eletrônico que **liga uma chave pública a uma identidade** (pessoa, empresa, site). É emitido por uma **Autoridade Certificadora (AC)**. No Brasil, a estrutura oficial é a **ICP-Brasil**. O cadeado do **HTTPS** usa certificado do site.

> **Pegadinha:** assinar digitalmente **não** é criptografar. A assinatura prova quem assinou e que nada mudou; o conteúdo continua legível.

#### Golpes e comportamentos de risco

- **Engenharia social:** enganar a **pessoa** (e não a máquina) para obter dados ou acesso.
- **Phishing:** mensagem ou site falso, imitando banco ou órgão, para roubar dados.
- **Spam:** mensagem em massa não solicitada.
- **Boato (hoax):** história falsa que circula pedindo "repasse".
- Cuidados (veja também o item 11): desconfie de links e anexos inesperados, confira o endereço do site, **não clique** em links de e-mail "urgente", faça atualizações e use antivírus.

> **Revisão rápida:**
>
> - CID + autenticidade + não repúdio.
> - 2FA = fatores de **categorias** diferentes.
> - Simétrica: uma chave; assimétrica: duas.
> - Assinatura digital: chave **privada** assina; pública confere.
> - Certificado liga chave pública a identidade (AC emite).

### 11. Ameaças virtuais

> **Em 30 segundos:** **malware** é todo programa malicioso. Os tipos se diferenciam pela **forma de agir**: vírus infecta arquivos, worm se espalha sozinho, trojan se disfarça, ransomware sequestra dados, spyware espiona. **Phishing** engana a pessoa; **pharming** engana o sistema (DNS).

#### Malwares (programas maliciosos)

| Praga | Como age | Chave para lembrar |
| --- | --- | --- |
| **Vírus** | Se anexa a um arquivo/programa e precisa que o usuário o execute | Depende de hospedeiro e de ação |
| **Worm** (verme) | Se replica sozinho pela rede, sem hospedeiro nem ação do usuário | Lentidão e consumo de rede |
| **Cavalo de Troia** (trojan) | Parece legítimo (jogo, "foto"), mas executa algo mal-intencionado; não se replica | Disfarce |
| **Ransomware** | Criptografa os arquivos e exige resgate | Sequestro de dados |
| **Spyware** | Espiona e envia informações a terceiros | Espionagem |
| **Keylogger** | Tipo de spyware que grava as teclas digitadas (senhas) | Captura de teclado |
| **Screenlogger** | Registra a tela/cliques (burla teclado virtual) | Captura de tela |
| **Adware** | Exibe propaganda indesejada | Anúncios |
| **Backdoor** | Porta dos fundos: acesso remoto escondido | Acesso do invasor |
| **Hijacker** | Sequestra o navegador: muda página inicial e buscador, abre anúncios | Navegador alterado |
| **Bomba lógica** | Fica dormente e dispara quando uma condição ocorre (data, evento) | Gatilho |
| **Bot / botnet** | Máquina "zumbi" controlada à distância; botnet = rede de zumbis | Usada em DDoS e spam |
| **Rootkit** | Esconde a presença do invasor e de outros malwares | Camuflagem |

#### Ataques e golpes

| Ataque | Como funciona |
| --- | --- |
| **Phishing** | Isca (e-mail, SMS, site falso) para o usuário entregar dados |
| **Spear phishing** | Phishing direcionado a pessoa/empresa específica |
| **Pharming** | Redireciona para site falso mesmo digitando o endereço certo (adultera o DNS) |
| **Smishing / Vishing** | Golpe por SMS / por ligação de voz |
| **DoS** | Sobrecarrega um serviço para tirá-lo do ar (ataca a disponibilidade) |
| **DDoS** | DoS distribuído: partindo de muitas máquinas (botnet) |
| **Sniffer / sniffing** | Captura o tráfego da rede (por isso HTTPS e VPN ajudam) |
| **Spoofing** | Falsificação de identidade (IP, e-mail, remetente) |
| **Man-in-the-middle** | Atacante no meio da comunicação, lendo/alterando |
| **Força bruta** | Tenta muitas senhas até acertar |
| **Zero-day** | Explora falha ainda desconhecida do fabricante |

#### Como se proteger

- Antivírus e sistema **atualizados**, firewall ativo.
- Não abrir anexos nem links suspeitos; baixar programas só de fontes oficiais.
- Senhas fortes e 2FA; **backup** (a melhor defesa contra ransomware, desde que a cópia fique **desconectada**).
- **Não pagar resgate**: não há garantia de recuperação.

> **Macete:** **V**írus precisa de **V**ocê (executar). **W**orm se espalha sozinho, como verme que rasteja pela rede. **T**rojan = **T**raição (disfarce).

> **Pegadinha:** **vírus × worm.** Se a questão diz "sem ação do usuário / se propaga pela rede" → worm. "Se anexa a arquivos" → vírus. **Trojan não infecta outros arquivos nem se multiplica.**

> **Pegadinha:** **phishing × pharming.** Phishing precisa que você **morda a isca** (clique); no pharming você **digita o endereço certo** e é desviado.

> **Cai em prova:** associar o nome à descrição; saber que **DDoS** usa muitas máquinas; keylogger = teclado; ransomware = resgate; ataques contra a **disponibilidade** (DoS) × a **confidencialidade** (sniffer, keylogger).

### 12. Antivírus, firewall e backup

> **Em 30 segundos:** **antivírus** detecta e remove malware; **firewall** filtra o tráfego da rede e **não** é antivírus; **backup** é a cópia de segurança que protege a **disponibilidade**. Três tipos de backup caem sempre: **completo**, **incremental** e **diferencial**.

#### Antivírus

- Detecta, bloqueia e remove malware. Em geral usa:
    - **assinatura** (reconhece pragas já conhecidas; por isso precisa de **atualização constante**);
    - **heurística/comportamento** (identifica ações suspeitas, mesmo de pragas novas).
- Arquivos suspeitos podem ir para a **quarentena** (isolados, sem causar dano).
- Não é infalível: não protege sozinho contra engenharia social, e pode falhar com pragas novas (zero-day).
- O Windows traz o **Microsoft Defender** (antivírus e proteção embutidos).

#### Firewall

- Filtra o tráfego entre a rede e a internet (ou entre redes), **permitindo ou bloqueando** conexões segundo regras.
- Pode ser **software** (firewall do sistema) ou hardware/appliance.
- **Protege contra acessos não autorizados** vindos da rede; **não** remove vírus já instalados e **não** substitui o antivírus.

| | Antivírus | Firewall |
| --- | --- | --- |
| **Função** | Detectar e remover malware | Filtrar conexões de rede |
| **Olha** | Arquivos e programas | Tráfego e portas |
| **Limpa vírus?** | Sim | Não |

#### Outros recursos de proteção

- **IDS** (sistema de detecção de intrusão): **detecta** atividade suspeita e **alerta**. **IPS** (prevenção): detecta e **bloqueia**.
- Atualizações do sistema e dos programas corrigem falhas de segurança; adie-as e você fica exposto.
- **VPN:** cria um **túnel criptografado** pela internet (acesso seguro a rede remota ou em Wi-Fi público).
- **Proxy:** intermediário entre o usuário e a internet (controle, filtro e cache).
- **Navegação:** observe o cadeado/HTTPS, mas lembre: site com cadeado **não** garante que o conteúdo seja confiável.

#### Backup (cópia de segurança)

Objetivo: **recuperar dados** após perda (falha, vírus, erro humano, roubo). Garante a **disponibilidade** e ajuda a restaurar a **integridade**. Backup precisa ser **testado** (restaurar de verdade).

| Tipo | O que copia | Atributo de arquivamento | Restauração |
| --- | --- | --- | --- |
| **Completo (full)** | Tudo o que foi selecionado | Desmarca | Só ele (a mais simples) |
| **Incremental** | O que mudou desde o último backup (completo ou incremental) | Desmarca | Último completo + todos os incrementais, em ordem |
| **Diferencial** | O que mudou desde o último completo | Não desmarca | Último completo + só o último diferencial |
| **Cópia** | Os selecionados, sem alterar o atributo | Não altera | Independe da rotina |
| **Diário** | Só arquivos modificados no dia | Não altera | Complementar |

- **Atributo de arquivamento** (marcador "arquivo modificado"): indica que o arquivo mudou desde o último backup.
- **Incremental:** o **mais rápido e menor** de fazer, mas a **restauração é a mais lenta**.
- **Diferencial:** cresce a cada dia (acumula mudanças desde o completo); restaura mais rápido que o incremental.
- **Completo:** demora e ocupa mais, mas é o mais simples de restaurar.

> **Exemplo:** completo no domingo. Segunda: altera A. Terça: altera B. Quarta: perda de dados.
>
> - **Incremental:** segunda copia A; terça copia **só B**. Restaura: completo + seg + ter.
> - **Diferencial:** segunda copia A; terça copia **A e B**. Restaura: completo + só a terça.

#### Regra 3-2-1

**3** cópias dos dados, em **2** tipos de mídia diferentes, com **1** cópia **fora do local** (outra sala, nuvem). Mídias comuns: HD externo, pen drive, fita, **nuvem**.

> **Macete:** diferencial = "diferença desde o completo" (cresce todo dia). Incremental = "só o incremento de hoje" (pequeno, mas precisa da corrente toda).

> **Pegadinha:** o firewall **não** elimina vírus; o antivírus **não** substitui o firewall; e **sincronizar** não é backup (apagou lá, apagou aqui).

> **Cai em prova:** qual backup desmarca o atributo (completo e incremental); qual restaura mais rápido (completo); qual é mais rápido de realizar (incremental); que backup ideal é guardado **também fora** do computador original.

> **Revisão rápida:**
>
> - Antivírus remove malware; firewall filtra conexões.
> - Completo e incremental **desmarcam**; diferencial e cópia **não**.
> - Incremental = menor e mais rápido de fazer, restauração mais longa.
> - Diferencial = acumula desde o último completo.
> - Regra 3-2-1.
