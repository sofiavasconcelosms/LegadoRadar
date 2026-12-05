
import re


def definir_prioridade(indicador, evidencia, valor=None):
    """
    Define a prioridade de investigação com base
    no tipo e na intensidade do indicador.

    A prioridade não representa uma confirmação
    da gravidade da dívida técnica.
    """

    prioridade = "Baixa"
    justificativa = "Indicador identificado para acompanhamento."

    if indicador == "FIXME":
        prioridade = "Alta"
        justificativa = (
            "O código contém uma indicação explícita de "
            "problema que precisa ser corrigido."
        )

    elif indicador == "HACK":
        prioridade = "Média"
        justificativa = (
            "O código sinaliza uma possível solução improvisada "
            "que merece investigação."
        )

    elif indicador == "TODO":
        prioridade = "Baixa"
        justificativa = (
            "O código registra uma tarefa ou melhoria pendente."
        )

    elif indicador in (
        "Tamanho do método",
        "Quantidade de parâmetros",
        "Tamanho do arquivo"
    ):
        resultado = re.search(r"\d+", evidencia)

        if resultado:
            numero = int(resultado.group())
        else:
            return prioridade, justificativa

        if indicador == "Tamanho do método":
            if numero > 50:
                prioridade = "Alta"
                justificativa = (
                    "O método ultrapassa significativamente o limite "
                    "de tamanho definido pelo analisador."
                )
            else:
                prioridade = "Média"
                justificativa = (
                    "O método ultrapassa o limite de tamanho definido "
                    "e merece avaliação de sua responsabilidade."
                )

        elif indicador == "Quantidade de parâmetros":
            if numero >= 7:
                prioridade = "Alta"
                justificativa = (
                    "A quantidade de parâmetros é elevada e pode "
                    "dificultar a utilização e evolução do método."
                )
            else:
                prioridade = "Média"
                justificativa = (
                    "O método possui mais parâmetros que o limite "
                    "estabelecido pelo analisador."
                )

        elif indicador == "Tamanho do arquivo":
            if numero > 500:
                prioridade = "Alta"
                justificativa = (
                    "O arquivo possui um volume elevado de linhas "
                    "e merece investigação de sua organização."
                )
            else:
                prioridade = "Média"
                justificativa = (
                    "O arquivo ultrapassa o limite de tamanho definido."
                )

    elif indicador == "Comprimento da linha":
        numero = valor if valor is not None else len(evidencia)

        if numero > 200:
            prioridade = "Média"
            justificativa = (
                "A linha possui um comprimento muito elevado, "
                "o que pode prejudicar a leitura."
            )
        else:
            prioridade = "Baixa"
            justificativa = (
                "A linha ultrapassa o limite de comprimento definido."
            )

    return prioridade, justificativa


def limpar_linha_java(linha, em_bloco_comentario):
    """
    Separa o código dos comentários e textos literais.
    Preserva apenas o código para a análise estrutural.
    Também retorna os comentários encontrados.
    """

    codigo = []
    comentarios = []

    i = 0
    comentario_atual = ""
    aspas = None

    while i < len(linha):
        caractere = linha[i]
        proximo = linha[i + 1] if i + 1 < len(linha) else ""

        if em_bloco_comentario:
            if caractere == "*" and proximo == "/":
                comentarios.append(comentario_atual)
                comentario_atual = ""
                em_bloco_comentario = False
                codigo.extend([" ", " "])
                i += 2
                continue

            comentario_atual += caractere
            codigo.append(" ")
            i += 1
            continue

        if aspas:
            if caractere == "\\":
                codigo.append(" ")
                if i + 1 < len(linha):
                    codigo.append(" ")
                    i += 2
                    continue

            if caractere == aspas:
                aspas = None

            codigo.append(" ")
            i += 1
            continue

        if caractere in ('"', "'"):
            aspas = caractere
            codigo.append(" ")
            i += 1
            continue

        if caractere == "/" and proximo == "/":
            comentarios.append(linha[i + 2:])
            codigo.extend([" "] * (len(linha) - i))
            break

        if caractere == "/" and proximo == "*":
            em_bloco_comentario = True
            comentario_atual = ""
            codigo.extend([" ", " "])
            i += 2
            continue

        codigo.append(caractere)
        i += 1

    if em_bloco_comentario and comentario_atual:
        comentarios.append(comentario_atual)

    return "".join(codigo), comentarios, em_bloco_comentario


def contar_parametros(parameters):
    """
    Conta os parâmetros de uma declaração de método,
    ignorando vírgulas dentro de tipos genéricos e estruturas
    aninhadas.
    """

    if not parameters.strip():
        return 0

    quantidade = 1
    profundidade = 0

    pares = {
        "<": ">",
        "(": ")",
        "[": "]",
        "{": "}"
    }

    fechamentos = {valor: chave for chave, valor in pares.items()}

    for caractere in parameters:
        if caractere in pares:
            profundidade += 1

        elif caractere in fechamentos:
            profundidade = max(0, profundidade - 1)

        elif caractere == "," and profundidade == 0:
            quantidade += 1

    return quantidade


def analyze_code(source_code, filename):
    issues = []
    lines = source_code.splitlines()

    patterns = {
        "TODO": "Tarefa ou melhoria pendente",
        "FIXME": "Problema que precisa de correção",
        "HACK": "Possível solução improvisada"
    }

    # Prepara as linhas para análise, separando
    # comentários e textos literais do código.
    codigo_limpo = []
    em_bloco_comentario = False

    for number, line in enumerate(lines, start=1):
        codigo, comentarios, em_bloco_comentario = (
            limpar_linha_java(line, em_bloco_comentario)
        )

        codigo_limpo.append(codigo)

        # 1. Identificação de TODO, FIXME e HACK
        # somente dentro de comentários.
        for comentario in comentarios:
            for keyword, description in patterns.items():
                if re.search(
                    rf"\b{keyword}\b",
                    comentario,
                    re.IGNORECASE
                ):
                    issues.append({
                        "arquivo": filename,
                        "linha": number,
                        "categoria": description,
                        "evidencia": line.strip(),
                        "indicador": keyword
                    })

    # 2. Identificação de arquivos muito extensos
    if len(lines) > 300:
        issues.append({
            "arquivo": filename,
            "linha": 1,
            "categoria": "Arquivo muito extenso",
            "evidencia": f"O arquivo possui {len(lines)} linhas.",
            "indicador": "Tamanho do arquivo"
        })

    # 3. Identificação de linhas muito extensas
    for number, line in enumerate(lines, start=1):
        if len(line) > 120:
            issues.append({
                "arquivo": filename,
                "linha": number,
                "categoria": "Linha muito extensa",
                "evidencia": line.strip(),
                "indicador": "Comprimento da linha",
                "valor": len(line)
            })

    # 4. Identificação de métodos muito extensos
    # e com muitos parâmetros.

    method_pattern = re.compile(
        r"^\s*(?:public|protected|private)\s+"
        r"(?:(?:static|final|synchronized|abstract)\s+)*"
        r"[\w<>\[\].]+\s+(\w+)\s*\("
    )

    index = 0

    while index < len(codigo_limpo):
        match = method_pattern.search(codigo_limpo[index])

        if match:
            method_name = match.group(1)

            # Reúne a declaração do método,
            # mesmo quando está dividida em várias linhas.
            signature = ""
            opening_found = False

            for current in range(index, len(codigo_limpo)):
                signature += " " + codigo_limpo[current].strip()

                if ")" in signature and "{" in signature:
                    opening_found = True
                    break

            if opening_found:
                parameters = signature[
                    signature.find("(") + 1:
                    signature.rfind(")")
                ].strip()

                parameter_count = contar_parametros(parameters)

                # Conta as linhas do corpo do método,
                # ignorando chaves dentro de comentários e textos.
                brace_count = 0
                method_lines = 0
                found_opening_brace = False

                for current in range(index, len(codigo_limpo)):
                    line = codigo_limpo[current]

                    if "{" in line:
                        found_opening_brace = True

                    if found_opening_brace:
                        brace_count += line.count("{")
                        brace_count -= line.count("}")
                        method_lines += 1

                    if found_opening_brace and brace_count == 0:
                        break

                if found_opening_brace:
                    if method_lines > 30:
                        issues.append({
                            "arquivo": filename,
                            "linha": index + 1,
                            "categoria": "Método muito extenso",
                            "evidencia": (
                                f"O método '{method_name}' possui "
                                f"aproximadamente {method_lines} linhas."
                            ),
                            "indicador": "Tamanho do método"
                        })

                    if parameter_count > 4:
                        issues.append({
                            "arquivo": filename,
                            "linha": index + 1,
                            "categoria": "Excesso de parâmetros",
                            "evidencia": (
                                f"O método '{method_name}' possui "
                                f"{parameter_count} parâmetros."
                            ),
                            "indicador": "Quantidade de parâmetros"
                        })

        index += 1

    # 5. Define a prioridade e sua justificativa
    for issue in issues:
        prioridade, justificativa = definir_prioridade(
            issue["indicador"],
            issue["evidencia"],
            issue.get("valor")
        )

        issue["prioridade"] = prioridade
        issue["justificativa_prioridade"] = justificativa

    return issues
