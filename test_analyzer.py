
import unittest
from analyzer import analyze_code, definir_prioridade


class TestAnalyzer(unittest.TestCase):

    # Testes de identificação

    def test_identifica_todo(self):
        codigo = """
        // TODO: melhorar esse trecho
        public class Exemplo {
        }
        """

        resultados = analyze_code(codigo, "Exemplo.java")

        self.assertTrue(
            any(item["indicador"] == "TODO" for item in resultados)
        )

    def test_identifica_fixme_com_prioridade_alta(self):
        codigo = """
        // FIXME: corrigir esse problema
        public class Exemplo {
        }
        """

        resultados = analyze_code(codigo, "Exemplo.java")

        fixme = next(
            item for item in resultados
            if item["indicador"] == "FIXME"
        )

        self.assertEqual(fixme["prioridade"], "Alta")

    def test_identifica_excesso_de_parametros(self):
        codigo = """
        public class RelatorioController {
            public void gerarRelatorio(
                String nome,
                String periodo,
                String formato,
                String usuario,
                String departamento
            ) {
                System.out.println(nome);
            }
        }
        """

        resultados = analyze_code(codigo, "RelatorioController.java")

        self.assertTrue(
            any(
                item["indicador"] == "Quantidade de parâmetros"
                for item in resultados
            )
        )

    def test_identifica_metodo_extenso(self):
        corpo = "\n".join(
            [f'                System.out.println("Etapa {i}");'
             for i in range(35)]
        )

        codigo = f"""
        public class RelatorioController {{
            public void gerarRelatorio() {{
        {corpo}
            }}
        }}
        """

        resultados = analyze_code(codigo, "RelatorioController.java")

        self.assertTrue(
            any(
                item["indicador"] == "Tamanho do método"
                for item in resultados
            )
        )

    def test_codigo_sem_indicadores(self):
        codigo = """
        public class Exemplo {
            public void executar() {
                int numero = 10;
                System.out.println(numero);
            }
        }
        """

        resultados = analyze_code(codigo, "Exemplo.java")

        self.assertEqual(len(resultados), 0)

    # Testes dos limites de prioridade

    def test_metodo_com_50_linhas_prioridade_media(self):
        prioridade, _ = definir_prioridade(
            "Tamanho do método",
            "O método 'executar' possui aproximadamente 50 linhas."
        )

        self.assertEqual(prioridade, "Média")

    def test_metodo_com_51_linhas_prioridade_alta(self):
        prioridade, _ = definir_prioridade(
            "Tamanho do método",
            "O método 'executar' possui aproximadamente 51 linhas."
        )

        self.assertEqual(prioridade, "Alta")

    def test_6_parametros_prioridade_media(self):
        prioridade, _ = definir_prioridade(
            "Quantidade de parâmetros",
            "O método 'executar' possui 6 parâmetros."
        )

        self.assertEqual(prioridade, "Média")

    def test_7_parametros_prioridade_alta(self):
        prioridade, _ = definir_prioridade(
            "Quantidade de parâmetros",
            "O método 'executar' possui 7 parâmetros."
        )

        self.assertEqual(prioridade, "Alta")

    def test_arquivo_com_300_linhas_sem_indicador(self):
        codigo = "\n".join(["linha"] * 300)

        resultados = analyze_code(codigo, "Exemplo.java")

        self.assertFalse(
            any(item["indicador"] == "Tamanho do arquivo"
                for item in resultados)
        )

    def test_arquivo_com_501_linhas_prioridade_alta(self):
        codigo = "\n".join(["linha"] * 501)

        resultados = analyze_code(codigo, "Exemplo.java")

        arquivo = next(
            item for item in resultados
            if item["indicador"] == "Tamanho do arquivo"
        )

        self.assertEqual(arquivo["prioridade"], "Alta")

    def test_linha_com_200_caracteres_prioridade_baixa(self):
        codigo = "x" * 200

        resultados = analyze_code(codigo, "Exemplo.java")

        linha = next(
            item for item in resultados
            if item["indicador"] == "Comprimento da linha"
        )

        self.assertEqual(linha["prioridade"], "Baixa")

    def test_linha_com_201_caracteres_prioridade_media(self):
        codigo = "x" * 201

        resultados = analyze_code(codigo, "Exemplo.java")

        linha = next(
            item for item in resultados
            if item["indicador"] == "Comprimento da linha"
        )

        self.assertEqual(linha["prioridade"], "Média")

    def test_todo_dentro_de_string_nao_e_identificado(self):
        codigo = '''
        public class Teste {
        String mensagem = "TODO: verificar cadastro";
        }
        '''

        resultado = analyze_code(codigo, "Teste.java")

        self.assertFalse(
        any(item["indicador"] == "TODO" for item in resultado)
        )   

    def test_parametros_genericos_contados_corretamente(self):
        codigo = '''
        public class Teste {
            public void processar(
                Map<String, Integer> dados,
                String nome,
                int idade,
                boolean ativo
            ) {
                System.out.println(nome);
            }
        }
        '''

        resultado = analyze_code(codigo, "Teste.java")

        self.assertFalse(
            any(
                item["indicador"] == "Quantidade de parâmetros"
                for item in resultado
            )
        )

    def test_linha_considera_espacos_nas_extremidades(self):
        linha = " " + ("a" * 199) + " "

        resultado = analyze_code(linha, "Teste.java")

        indicador = next(
            item for item in resultado
            if item["indicador"] == "Comprimento da linha"
        )

        self.assertEqual(indicador["prioridade"], "Média")


if __name__ == "__main__":
    unittest.main()
