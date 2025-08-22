import re
import pandas as pd
import csv
import io
from flask import send_file


class TextFilter:
    def __init__(self, text):
        self.text = text

    def remove_keywords(self, keywords):
        """Remove palavras-chave específicas do texto."""
        pattern = '|'.join(re.escape(keyword) for keyword in keywords)
        self.text = re.sub(pattern, '', self.text)
        return self

    def remove_short_words(self, min_length):
        """Remove palavras com menos de `min_length` caracteres."""
        words = self.text.split()
        self.text = ' '.join(word for word in words if len(word) >= min_length)
        return self

    def remove_empty_lines(self):
        """Remove linhas em branco do texto."""
        self.text = '\n'.join(line for line in self.text.splitlines() if line.strip())
        return self

    def remove_extra_newlines(self):
        """Remove quebras de linha desnecessárias e espaços extras."""
        self.texto = re.sub(r'\n+', '\n', self.texto)  # Remove múltiplas quebras de linha
        self.texto = re.sub(r'\s{2,}', ' ', self.texto)  # Remove espaços adicionais

    def format_headers(self):
        """Adiciona formatação aos cabeçalhos, se necessário."""
        # Exemplo: Adiciona uma linha em branco antes de cada cabeçalho
        self.texto = re.sub(r'(CATÁLISE|ESTRUTURAÇÃO DE FUNDOS)', r'\n\1', self.texto)

    def buscar_informacoes(self, regex):
        palavras_chave = regex
        dados = {}
        for chave, regex in palavras_chave.items():
            resultados = re.findall(regex, self.text)
            # Usar set para remover duplicatas, e depois converter de volta para lista
            resultados_unicos = list(set(resultados))
            dados[chave] = resultados_unicos if resultados_unicos else ['Não encontrado']
        return dados

    def exportar_para_csv(self, dados, caminho_arquivo):
        with open(caminho_arquivo, mode='w', newline='', encoding='utf-8') as arquivo_csv:
            escritor = csv.writer(arquivo_csv)
            escritor.writerow(dados.keys())  # Cabeçalhos
            escritor.writerow(dados.values())  # Valores

    def exportar_para_excel(self, dados, caminho_arquivo):
        df = pd.DataFrame([dados])  # Cria um DataFrame a partir dos dados
        df.to_excel(caminho_arquivo, index=False)  # Exporta para Excel
