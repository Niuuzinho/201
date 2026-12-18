### 7. Ferramentas de busca

Os operadores do Google valem na prova de Informática:

| Operador | Exemplo | Efeito |
| --- | --- | --- |
| "aspas" | "lei 8.112" | Frase exata |
| - | concurso -2024 | Exclui o termo |
| site: | site:ufba.br edital | Só naquele site |
| filetype: | edital filetype:pdf | Só aquele tipo de arquivo |
| OR | UFBA OR UFRB | Um ou outro |
| * | "como fazer * de bolo" | Curinga para palavra desconhecida |
| intitle: | intitle:edital | Termo no título |

- A busca por imagem e por voz também existe. Resultados patrocinados aparecem marcados como anúncio.
- **Boas práticas:** usar termos específicos, conferir a fonte e a data dos resultados.

### 8. Computação em nuvem

Arquivos e programas ficam em **servidores na internet**, não no seu computador. Exemplos: OneDrive, Google Drive, Dropbox, iCloud.

- **Vantagens:** acesso de qualquer lugar, edição simultânea, compartilhamento com permissão de ver, comentar ou editar, cópia de segurança automática, menor custo de infraestrutura.
- **Desvantagens:** depende de internet; preocupações de privacidade e de quem hospeda os dados.
- **Modelos de serviço:** **SaaS** (software pronto, ex.: Gmail, Office 365), **PaaS** (plataforma para desenvolver), **IaaS** (infraestrutura alugada: servidores, rede, armazenamento).
- **Modelos de implantação:** nuvem pública, privada e híbrida.
- **Sincronização:** o arquivo local e o da nuvem ficam iguais. Apagar em um pode apagar no outro (confira a lixeira da nuvem).

### 9. Redes de computadores

- **Abrangência:** **PAN** (pessoal, Bluetooth), **LAN** (local, um prédio), **MAN** (cidade), **WAN** (longa distância; a internet é a maior).
- **Topologias:** estrela (todos ligados a um ponto central, a mais comum), barramento, anel, malha.
- **Equipamentos:** **roteador** (liga redes diferentes e distribui a internet), **switch** (liga computadores na rede local), **hub** (repete o sinal para todos, obsoleto), **modem** (converte o sinal da operadora), **access point** (ponto de acesso Wi-Fi).
- **Meios:** cabo de par trançado (RJ-45), fibra óptica (luz, mais rápida), ondas de rádio (Wi-Fi).
- **Protocolos:** **TCP/IP** (base da internet), **DHCP** (distribui endereços IP automaticamente), **FTP** (transferir arquivos), **HTTP/HTTPS** (web), **SMTP, POP3, IMAP** (e-mail).
- **Recursos compartilhados:** pastas, impressoras e conexão. **Wi-Fi** seguro usa WPA2 ou WPA3 (evite redes abertas).

### 10. Segurança da informação

- **Pilares (CIDA):** **C**onfidencialidade (só quem pode acessa), **I**ntegridade (não foi alterado), **D**isponibilidade (está acessível quando precisa), mais **A**utenticidade (quem diz ser é quem é) e não repúdio.
- **Senha forte:** longa, misturando letras, números e símbolos, sem dados pessoais e sem reaproveitar em vários sites. Gerenciadores de senha ajudam.
- **Autenticação em dois fatores (2FA):** combina algo que você **sabe** (senha), **tem** (celular, token) ou **é** (digital, rosto).
- **Criptografia:** transforma o dado em código ilegível sem a chave. **Simétrica** usa a mesma chave para cifrar e decifrar; **assimétrica** usa um par (pública e privada).
- **Assinatura digital:** garante autenticidade e integridade (não é o mesmo que criptografar). **Certificado digital** identifica pessoa ou site.
- **Engenharia social:** enganar pessoas para obter dados. **Phishing:** e-mail ou site falso que imita um real para roubar dados. **Spam:** mensagem em massa não solicitada.
- **Backup** protege a **disponibilidade** (item 12).

> **Cai em prova:** confidencialidade ≠ integridade. Se o dado vazou, quebrou a confidencialidade. Se foi alterado, quebrou a integridade. Se saiu do ar, quebrou a disponibilidade.

### 11. Ameaças virtuais

| Praga | Como age |
| --- | --- |
| Vírus | Infecta arquivos e precisa ser executado para agir |
| Worm | Se espalha sozinho pela rede, sem precisar de execução |
| Cavalo de Troia (trojan) | Vem disfarçado de programa legítimo e abre acesso ao invasor |
| Ransomware | Criptografa os arquivos e pede resgate |
| Spyware / keylogger | Espiona; o keylogger grava o que você digita |
| Adware | Exibe propaganda indesejada |
| Backdoor | Abre porta para acesso remoto do invasor |
| Bot / botnet | Máquina controlada remotamente / rede delas |
| Rootkit | Esconde a presença do invasor no sistema |
| Ataque DoS / DDoS | Sobrecarrega um serviço para tirá-lo do ar (DDoS parte de muitas máquinas) |
| Pharming | Redireciona o usuário a um site falso (envenena o DNS) |
| Sniffer | Captura o tráfego da rede |
| Força bruta | Testa muitas senhas até acertar |

- **Phishing** engana a pessoa; **pharming** engana o sistema (mesmo digitando o endereço certo, vai para o site falso).
- **Malware** é o nome geral de programas maliciosos.

### 12. Antivírus, firewall e backup

- **Antivírus** detecta e remove pragas (por assinatura e por comportamento). Precisa estar atualizado. **Firewall** filtra o tráfego da rede, permitindo ou bloqueando conexões; **não** é antivírus e não limpa vírus.
- **Atualizações** do sistema e dos programas corrigem falhas de segurança.
- **VPN:** cria um túnel criptografado pela internet.
- **Tipos de backup:**
    - **Completo (full):** copia tudo.
    - **Incremental:** só o que mudou desde o último backup de **qualquer tipo** (rápido de fazer, lento de restaurar: precisa do completo e de todos os incrementais).
    - **Diferencial:** o que mudou desde o último **completo** (restaura com o completo + o último diferencial).
    - **Cópia (cópia simples):** copia sem alterar o marcador de arquivos já copiados.
- **Regra 3-2-1:** 3 cópias, em 2 mídias diferentes, 1 fora do local.
- **Atributo de arquivamento:** o completo e o incremental o desmarcam; o diferencial não.

> **Macete:** diferencial = "diferença até o completo" (cresce a cada dia). Incremental = "só o incremento de hoje" (pequeno, mas precisa da cadeia toda).
